"""Turn the principles into text: concise, verbose, by theme, checklist, JSON."""

import json
from dataclasses import asdict

from .principles import PRINCIPLES, THEMES, by_theme

TITLE = "The Zen of Harness, by Anuj Sadani"


def concise() -> str:
    lines = [TITLE, ""]
    lines += ["%d. %s" % (p.number, p.text) for p in PRINCIPLES]
    return "\n".join(lines) + "\n"


def verbose(examples: bool = False) -> str:
    lines = ["The Zen of Harness (Verbose Edition)", "by Anuj Sadani", ""]
    for p in PRINCIPLES:
        pad = " " * (len(str(p.number)) + 2)
        lines.append("%d. %s" % (p.number, p.text))
        lines.append("%s— %s" % (pad, p.explanation))
        if examples:
            lines.append("%sDo:    %s" % (pad, p.do))
            lines.append("%sDon't: %s" % (pad, p.dont))
        lines.append("")
    return "\n".join(lines)


def themed() -> str:
    lines = [TITLE + " — by theme", ""]
    for key, name in THEMES.items():
        lines.append(name)
        lines += ["  %d. %s" % (p.number, p.text) for p in by_theme(key)]
        lines.append("")
    return "\n".join(lines)


def checklist() -> str:
    """Markdown checklist for PR templates, AGENTS.md or CLAUDE.md."""
    lines = ["## Agent harness review checklist (Zen of Harness)", ""]
    for key, name in THEMES.items():
        lines.append("### " + name)
        lines += ["- [ ] %s _(#%d)_" % (p.do, p.number) for p in by_theme(key)]
        lines.append("")
    return "\n".join(lines)


def as_json() -> str:
    return json.dumps(
        {"themes": THEMES, "principles": [asdict(p) for p in PRINCIPLES]},
        ensure_ascii=False, indent=2,
    )
