"""The principles as structured data."""

from dataclasses import dataclass
from typing import Dict, List, Tuple

THEMES: Dict[str, str] = {
    'loop': 'Loop',
    'equip': 'Equip',
    'contain': 'Contain',
    'observe': 'Observe',
}


@dataclass(frozen=True)
class Principle:
    number: int
    text: str
    explanation: str
    theme: str
    do: str
    dont: str


PRINCIPLES: Tuple[Principle, ...] = (
    Principle(
        1, 'The model proposes; the harness verifies.',
        "The model suggests actions; the harness checks them against permissions, schemas and limits before anything happens. Nothing with a side effect should run on the model's word alone.",
        'loop',
        do='Validate tool arguments and permissions before executing a call.',
        dont='Pipe model output straight into a shell.',
    ),
    Principle(
        2, 'Every loop needs an exit.',
        "Agent loops can spin forever on a problem they can't solve. Enforce limits on steps, time, tokens and spend, and stop cleanly when one is hit.",
        'loop',
        do='Cap a run at 50 steps and $5, then report what was done.',
        dont="Run until the model decides it's finished.",
    ),
    Principle(
        3, 'Real errors are better than polite summaries.',
        'Feed the model the real result or error—trimmed and redacted, but not paraphrased. Swallowed or reworded errors leave it debugging blind.',
        'loop',
        do='Return the exit code, stderr and the failing line.',
        dont='Replace a stack trace with "the command failed".',
    ),
    Principle(
        4, 'A retry should never repeat a side effect.',
        "When the harness retries a failed step, it must know whether the first attempt already took effect. Track side effects so a retry doesn't send the email twice.",
        'loop',
        do='Record each completed action, and check the record before retrying.',
        dont='Blindly re-run a timed-out "send payment" step.',
    ),
    Principle(
        5, 'Every call should be able to time out.',
        'Tools hang, networks stall and processes deadlock. Give every tool call a timeout, cancel it where the tool allows, and tell the model clearly—remembering that a timed-out operation may still finish.',
        'equip',
        do='Set a timeout per tool and tell the model "timed out after 60s".',
        dont='Let one hung command freeze the whole agent.',
    ),
    Principle(
        6, 'Done means checked.',
        'An agent saying it finished is a claim, not a fact. The harness runs the checks—tests, linters, type checkers—before reporting completion, and feeds failures back into the loop.',
        'equip',
        do='Run the test suite after the last edit and loop on failures.',
        dont='Report success because the model said "all tests pass".',
    ),
    Principle(
        7, 'Memory is designed, not accumulated.',
        "Decide what memory stores, how it's retrieved and when it expires. Memory that only grows becomes slow, noisy and full of outdated facts.",
        'equip',
        do='Store decisions and preferences with dates, and expire them.',
        dont='Append every conversation to a file and load it all each time.',
    ),
    Principle(
        8, 'Permissions belong in code, not in prompts.',
        '"Never delete files" in a prompt is a request; a permission check in the harness is a rule. Enforce limits where the model can\'t talk its way around them.',
        'contain',
        do='Block writes outside the project directory in the tool layer.',
        dont='Rely on a line in the system prompt to keep the agent out of production.',
    ),
    Principle(
        9, "Grant nothing the task doesn't need.",
        'Give the agent—and every tool or skill it loads—the minimum permissions for the job. Start closed and open deliberately.',
        'contain',
        do='Run read-only until a task needs to write.',
        dont='Give every agent full shell, network and credential access by default.',
    ),
    Principle(
        10, 'Secrets belong in tools, never in context or logs.',
        "Credentials should be used inside tools, out of the model's sight, and redacted from traces and logs. Anything in the context window can end up in an output.",
        'contain',
        do='Let the tool attach the API key and show the model only the result.',
        dont='Paste a database password into the prompt.',
    ),
    Principle(
        11, "One user's context is never another's.",
        'Context, memory, files and traces must be isolated per user or tenant. A leak between users is a breach, even when a model caused it.',
        'contain',
        do='Scope memory and caches by user and test the boundary.',
        dont='Share one vector store across customers without filtering.',
    ),
    Principle(
        12, "If it isn't traced, it can't be debugged.",
        'Record each model call, tool call and result, so you can reconstruct what happened—including runs that "succeeded" but did the wrong thing. Redact sensitive data before storing.',
        'observe',
        do='Trace every step under a run ID you can replay.',
        dont='Keep only the final answer.',
    ),
    Principle(
        13, 'Resuming is better than restarting.',
        "Long tasks fail midway. Persist enough progress to resume from the last good state instead of starting over and repeating side effects. Decide who owns that state—the harness, the tool server behind a handle, or both—so it isn't silently nobody's.",
        'observe',
        do='Save state after each completed step.',
        dont='Restart a multi-step migration from step one after a crash, repeating completed writes.',
    ),
    Principle(
        14, 'Models change; the harness should outlast them.',
        'Models are replaced every few months. Keep model-specific details behind one interface, so swapping models changes configuration, not architecture.',
        'observe',
        do='Route all model calls through one adapter, and re-run evals on a swap.',
        dont="Scatter one vendor's API calls and prompt quirks through the codebase.",
    ),
)


def by_theme(theme: str) -> List[Principle]:
    """Return the principles in one theme (loop, equip, contain, observe)."""
    if theme not in THEMES:
        raise ValueError("unknown theme %r; choose from %s" % (theme, ", ".join(THEMES)))
    return [p for p in PRINCIPLES if p.theme == theme]


def get(number: int) -> Principle:
    """Return a principle by its stable number."""
    for p in PRINCIPLES:
        if p.number == number:
            return p
    raise KeyError(number)
