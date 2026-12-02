"""
The vendor's license-verification public key, built into the product.

None = development build: subscription licensing is not enforced. Before
shipping to customers, run `python -m scripts.manage license-keygen` once and
paste the printed public key here. It is deliberately not configurable through
settings or environment variables, which a customer could point at their own key.
"""
from __future__ import annotations

VENDOR_PUBLIC_KEY: str | None = None
