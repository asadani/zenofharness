# zenofharness

[![CI](https://github.com/asadani/zenofharness/actions/workflows/ci.yml/badge.svg)](https://github.com/asadani/zenofharness/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/zenofharness)](https://pypi.org/project/zenofharness/)

### The Zen of Harness: principles for the code around a model: the loop, tool execution, permissions, memory and tracing.

Many agent failures are harness failures. These principles cover the code that runs the agent loop, executes tools, enforces limits and records what happened.

`import this` gave Python a shared mindset. `import zenofharness` does the same for this corner of AI engineering: 14 short principles you can remember, cite by number and argue about.

```bash
pip install zenofharness         # or: uv pip install zenofharness / uv add zenofharness
uvx zenofharness --random        # run the CLI without installing (uv)
```

```python
>>> import zenofharness
The Zen of Harness, by Anuj Sadani

1. The model proposes; the harness verifies.
2. Every loop needs an exit.
...
```

---

## The principles

Numbers are stable across releases, so "see principle 3" in a review always means the same thing.

### Loop
1. The model proposes; the harness verifies.
2. Every loop needs an exit.
3. Real errors are better than polite summaries.
4. A retry should never repeat a side effect.

### Equip
5. Every call should be able to time out.
6. Done means checked.
7. Memory is designed, not accumulated.

### Contain
8. Permissions belong in code, not in prompts.
9. Grant nothing the task doesn't need.
10. Secrets belong in tools, never in context or logs.
11. One user's context is never another's.

### Observe
12. If it isn't traced, it can't be debugged.
13. Resuming is better than restarting.
14. Models change; the harness should outlast them.

Every principle comes with an explanation and a concrete do/don't example: `zenofharness --examples`.

---

## Usage

### On import

```python
import zenofharness               # prints the principles
from zenofharness import verbose  # prints them with explanations
```

Set `ZENOFHARNESS_QUIET=1` to import without printing.

### Command line

```bash
zenofharness               # the principles
zenofharness --verbose     # with explanations
zenofharness --examples    # with a do/don't example for each
zenofharness --themes      # grouped by theme
zenofharness -n 3          # one principle in full
zenofharness --random      # one at random: a daily reminder for your shell profile
zenofharness --checklist   # Markdown checklist for PRs and agent instructions
zenofharness --json        # machine-readable
```

`python -m zenofharness` works the same way.

### As data

```python
import os; os.environ["ZENOFHARNESS_QUIET"] = "1"
import zenofharness

zenofharness.get(3).text            # "Real errors are better than polite summaries."
zenofharness.by_theme("loop")    # list of Principle objects
[p.text for p in zenofharness.PRINCIPLES]
```

---

## Putting it into your workflow

A slogan is not a process. The principles help most where decisions are made:

- **Pull requests.** Paste `zenofharness --checklist` into `.github/pull_request_template.md`. Reviewers can then point to a principle by number.
- **Coding agents.** Add the checklist (or `zenofharness --themes`) to `AGENTS.md`, `CLAUDE.md` or your editor's rules file, so your agent works by the same standard you review by.
- **Onboarding.** `zenofharness --examples` is a short read for anyone new to the team's approach.

---

## What this is, and isn't

- It **is** a compact, opinionated philosophy and a shared vocabulary for teams.
- It **isn't** a linter, a framework or a replacement for engineering judgment.
- It's **vendor-neutral**: no principle depends on a particular model, framework or vendor.

---

## Contributing

The principles should evolve through discussion, not by decree. Propose a new principle, a rewording or a better example by opening an issue. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
