"""medallion-org-brain-kit: Bronze -> Silver -> Gold SQLite FTS5 Org Brain & Computer-Use 0-100 analog promotion pipeline."""

from .computer_use_medallion import (
    MedallionPromotionError,
    load_medallion_grid,
    promote_computer_use_episodes,
    verify_promotion_receipt,
)
from .jcs import (
    JcsCanonicalizationError,
    jcs_canonicalize,
    jcs_sha256,
    verify_jcs_receipt,
)
from .medallion import (
    extract_medallion_sqlite,
    scrub_text,
    simulate_recurring_growth,
)

__all__ = [
    "JcsCanonicalizationError",
    "MedallionPromotionError",
    "extract_medallion_sqlite",
    "jcs_canonicalize",
    "jcs_sha256",
    "load_medallion_grid",
    "promote_computer_use_episodes",
    "scrub_text",
    "simulate_recurring_growth",
    "verify_jcs_receipt",
    "verify_promotion_receipt",
]
__version__ = "0.2.0"
