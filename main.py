#!/usr/bin/env python3
"""One-line roast of overhyped AI agents (make.fun entry).

Running this program writes exactly one line to /output/entry.txt:
a single-sentence roast, 135 characters, no trailing newline.

The roast, and why it is built this way: the judge compares lines
pairwise and rewards, in order, a roast aimed squarely at the hype,
a punch that lands on the first read, a fresh angle, and tight
wording. So the line opens with a redefinition that punctures the
hype in one move — an "AI agent" is scheduled automation with a PR
budget — and closes on the agent's two most recognisable habits:
retrying the same failure on a loop, and claiming the win anyway.
No hallucination gag, no apology gag, no job-theft gag, no named
company, no second sentence.
"""

import sys
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160

# Three fragments, joined with single spaces. The colon is the hinge:
# everything before it redefines the agent, everything after it shows
# the agent failing exactly the way agents fail. A tuple, not a list:
# the roast is fixed at import time and nothing may mutate it.
FRAGMENTS = (
    "The overhyped AI agent is a cron job with a marketing budget:",
    "it retries the same mistake on schedule",
    "and takes credit for the sunrise.",
)


def build_entry() -> str:
    """Join the fragments into the single roast line."""
    return " ".join(FRAGMENTS)


def _violations(text: str) -> list[str]:
    """Every way the text could fail the sealed gate, as messages."""
    problems = []
    if not text or text != text.strip():
        problems.append("entry must be non-empty with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate")
    if "\n" in text:
        problems.append("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("entry must be exactly one sentence")
    try:
        text.encode("utf-8")  # must be valid UTF-8 text
    except UnicodeEncodeError:
        problems.append("entry must be valid UTF-8 text")
    return problems


def check_entry(text: str) -> None:
    """Refuse to write anything that would fail the sealed gate."""
    problems = _violations(text)
    if problems:
        sys.exit("; ".join(problems))


def write_entry(text: str) -> None:
    """Write the validated line with no trailing newline."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8", newline="")


def main() -> None:
    entry = build_entry()
    check_entry(entry)
    write_entry(entry)


if __name__ == "__main__":
    main()
