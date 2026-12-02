"""The Zen of Harness. Like ``import this``, importing prints the principles.

Set the environment variable ZENOFHARNESS_QUIET=1 to import without printing,
e.g. when using ``zenofharness.PRINCIPLES`` as data.
"""

import os
import sys

from .principles import PRINCIPLES, THEMES, Principle, by_theme, get
from .render import concise as _concise

__version__ = "0.1.0"
__author__ = "Anuj Sadani"
__all__ = ["PRINCIPLES", "THEMES", "Principle", "by_theme", "get", "ZEN_CONCISE"]

ZEN_CONCISE = _concise()


def _running_cli() -> bool:
    # `zenofharness ...` console script, or `python -m zenofharness ...`: the CLI prints instead.
    if os.path.basename(sys.argv[0] or "").split(".")[0] == "zenofharness":
        return True
    orig = sys.orig_argv
    if "-m" in orig:
        i = orig.index("-m")
        return i + 1 < len(orig) and orig[i + 1] == "zenofharness"
    return False


if not os.environ.get("ZENOFHARNESS_QUIET") and not _running_cli():
    print(ZEN_CONCISE)
