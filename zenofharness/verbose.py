"""``from zenofharness import verbose`` prints the verbose edition."""

import os

from .render import verbose as _verbose

VERBOSE_ZEN = _verbose()

if not os.environ.get("ZENOFHARNESS_QUIET"):
    print(VERBOSE_ZEN)
