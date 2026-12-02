"""
Subscription licensing: a signed, offline-verifiable license per customer.

The vendor signs a small JSON payload (customer, plan, doctor limit, expiry)
with an Ed25519 private key that never leaves the vendor's machine. Each
installation verifies it offline with the vendor public key built into the
product (`app.core.vendor_key`), so facilities without internet keep working.

Expiry never stops a facility mid-day: staff are warned 14 days ahead, then a
grace period (default 14 days) keeps everything running. Only after that are
new bookings, check-ins, queue calls and new patients refused (HTTP 402).
Finishing visits already under way, reading data and the assistant (which
raises emergency alerts) are never blocked. Renewal needs no restart: replace
the license file; it is re-read on the next check.

This backs the subscription contract; it is not DRM. Whoever can edit the
Python source can remove it, so the written contract remains the primary
protection.
"""
from __future__ import annotations

import base64
import enum
import json
import threading
from collections.abc import Callable
from datetime import datetime, timedelta, timezone
from pathlib import Path

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
from pydantic import AwareDatetime, BaseModel, Field, ValidationError

from app.core.errors import AtheerError

PRODUCT = "atheer"
WARN_DAYS = 14


class LicenseInactive(AtheerError):
    """The subscription has lapsed past its grace period, or no valid license is installed."""

    status_code = 402
    code = "license_inactive"


class License(BaseModel):
    product: str = PRODUCT
    license_id: str = Field(min_length=1, max_length=64)
    customer: str = Field(min_length=1, max_length=200)
    plan: str = Field(min_length=1, max_length=40)
    max_doctors: int | None = Field(default=None, ge=1)
    issued_at: AwareDatetime
    expires_at: AwareDatetime
    grace_days: int = Field(default=14, ge=0, le=90)


class LicenseStatus(str, enum.Enum):
    DEVELOPMENT = "development"  # no vendor key built in: not enforced
    VALID = "valid"
    GRACE = "grace"
    EXPIRED = "expired"
    MISSING = "missing"
    INVALID = "invalid"


ALLOWS_OPERATION = frozenset({LicenseStatus.DEVELOPMENT, LicenseStatus.VALID, LicenseStatus.GRACE})


class LicenseState(BaseModel):
    status: LicenseStatus
    license: License | None = None
    days_remaining: int | None = None
    message_en: str = ""
    message_ar: str = ""

    @property
    def allows_operation(self) -> bool:
        return self.status in ALLOWS_OPERATION

    def summary(self) -> dict:
        """Safe for /health: no customer details."""
        lic = self.license
        return {
            "status": self.status.value,
            "plan": lic.plan if lic else None,
            "expires_at": lic.expires_at.isoformat() if lic else None,
            "days_remaining": self.days_remaining,
            "message": self.message_en or None,
            "message_ar": self.message_ar or None,
        }


# ------------------------------------------------------------------ vendor side

def _canonical(payload: dict) -> bytes:
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def generate_vendor_keypair() -> tuple[bytes, str]:
    """(private key PEM — keep offline, base64 public key — build into the product)."""
    key = Ed25519PrivateKey.generate()
    pem = key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
                            serialization.NoEncryption())
    pub = key.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    return pem, base64.b64encode(pub).decode()


def issue_license(private_key_pem: bytes, lic: License) -> bytes:
    key = serialization.load_pem_private_key(private_key_pem, password=None)
    if not isinstance(key, Ed25519PrivateKey):
        raise ValueError("The license signing key must be an Ed25519 private key.")
    payload = lic.model_dump(mode="json")
    signature = base64.b64encode(key.sign(_canonical(payload))).decode()
    return json.dumps({"license": payload, "signature": signature}, ensure_ascii=False, indent=2).encode()


# ------------------------------------------------------------------ facility side

def evaluate(raw: bytes | None, public_key_b64: str | None, now: datetime) -> LicenseState:
    """Pure function: license bytes + vendor key + time -> state."""
    if not public_key_b64:
        return LicenseState(status=LicenseStatus.DEVELOPMENT)
    if raw is None:
        return LicenseState(
            status=LicenseStatus.MISSING,
            message_en="No license installed. Contact your vendor to activate Atheer.",
            message_ar="لا يوجد ترخيص. تواصل مع المورّد لتفعيل أثير.",
        )
    try:
        doc = json.loads(raw)
        payload = doc["license"]
        signature = base64.b64decode(doc["signature"])
        Ed25519PublicKey.from_public_bytes(base64.b64decode(public_key_b64)).verify(signature, _canonical(payload))
        lic = License.model_validate(payload)
        if lic.product != PRODUCT:
            raise ValueError("license is for another product")
    except (InvalidSignature, ValidationError, ValueError, KeyError, TypeError):
        return LicenseState(
            status=LicenseStatus.INVALID,
            message_en="The license file is invalid or has been modified. Contact your vendor.",
            message_ar="ملف الترخيص غير صالح أو معدَّل. تواصل مع المورّد.",
        )

    now = now.astimezone(timezone.utc)
    expires = lic.expires_at.astimezone(timezone.utc)
    grace_end = expires + timedelta(days=lic.grace_days)
    if now <= expires:
        days = (expires - now).days
        if days < WARN_DAYS:
            return LicenseState(
                status=LicenseStatus.VALID, license=lic, days_remaining=days,
                message_en=f"The Atheer subscription ends in {days} days. Renew to avoid interruption.",
                message_ar=f"ينتهي اشتراك أثير خلال {days} يومًا. جدّد الاشتراك لتجنّب التوقف.",
            )
        return LicenseState(status=LicenseStatus.VALID, license=lic, days_remaining=days)
    if now <= grace_end:
        days = (grace_end - now).days
        return LicenseState(
            status=LicenseStatus.GRACE, license=lic, days_remaining=days,
            message_en=f"The Atheer subscription has ended. Service continues for {days} more days; renew now.",
            message_ar=f"انتهى اشتراك أثير. يستمر العمل {days} يومًا إضافية فقط؛ جدّد الاشتراك الآن.",
        )
    return LicenseState(
        status=LicenseStatus.EXPIRED, license=lic, days_remaining=0,
        message_en="The Atheer subscription and grace period have ended. Renew to resume service.",
        message_ar="انتهى اشتراك أثير وفترة السماح. جدّد الاشتراك لاستئناف الخدمة.",
    )


class LicenseGuard:
    """Caches the state; re-reads the file when it changes or every `refresh_seconds` (renewal without restart)."""

    def __init__(self, path: Path, public_key_b64: str | None, *,
                 now: Callable[[], datetime] = lambda: datetime.now(timezone.utc),
                 refresh_seconds: float = 300) -> None:
        self.path = Path(path)
        self._key = public_key_b64
        self._now = now
        self._refresh = timedelta(seconds=refresh_seconds)
        self._lock = threading.Lock()
        self._state: LicenseState | None = None
        self._checked_at: datetime | None = None
        self._mtime: float | None = None

    def state(self) -> LicenseState:
        now = self._now()
        try:
            mtime: float | None = self.path.stat().st_mtime
        except OSError:
            mtime = None
        with self._lock:
            stale = (self._state is None or mtime != self._mtime
                     or self._checked_at is None or now - self._checked_at >= self._refresh)
            if stale:
                raw = self.path.read_bytes() if mtime is not None else None
                self._state = evaluate(raw, self._key, now)
                self._checked_at, self._mtime = now, mtime
            return self._state  # type: ignore[return-value]

    def require(self) -> LicenseState:
        state = self.state()
        if not state.allows_operation:
            raise LicenseInactive(state.message_en, state.message_ar)
        return state

    def doctor_limit(self) -> int | None:
        state = self.state()
        return state.license.max_doctors if state.license else None
