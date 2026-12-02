"""Command line: ``zenofharness`` or ``python -m zenofharness``."""

import argparse
import random
import sys

from . import __version__
from . import render
from .principles import PRINCIPLES, get


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="zenofharness", description="The Zen of Harness.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("-v", "--verbose", action="store_true", help="principles with explanations")
    mode.add_argument("-e", "--examples", action="store_true", help="verbose, plus a do/don't example for each")
    mode.add_argument("-t", "--themes", action="store_true", help="grouped by theme: loop, equip, contain, observe")
    mode.add_argument("-n", "--number", type=int, metavar="N", help="show one principle in full (1-%d)" % len(PRINCIPLES))
    mode.add_argument("-r", "--random", action="store_true", help="one random principle, e.g. for a daily reminder")
    mode.add_argument("--checklist", action="store_true", help="Markdown checklist for PR templates or AGENTS.md")
    mode.add_argument("--json", action="store_true", help="machine-readable output")
    parser.add_argument("--version", action="version", version="zenofharness " + __version__)
    args = parser.parse_args(argv)

    if args.verbose:
        out = render.verbose()
    elif args.examples:
        out = render.verbose(examples=True)
    elif args.themes:
        out = render.themed()
    elif args.checklist:
        out = render.checklist()
    elif args.json:
        out = render.as_json()
    elif args.number is not None or args.random:
        try:
            p = random.choice(PRINCIPLES) if args.random else get(args.number)
        except KeyError:
            parser.error("principle number must be 1-%d" % len(PRINCIPLES))
        out = "%d. %s\n   %s\n   Do:    %s\n   Don't: %s" % (p.number, p.text, p.explanation, p.do, p.dont)
    else:
        out = render.concise()
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
