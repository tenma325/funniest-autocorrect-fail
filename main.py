#!/usr/bin/env python3
"""Entry for make.fun: Funniest Autocorrect Fail.

The entry is one line under 200 characters that reads as a
hilarious autocorrect fail. The fail chosen is the most
dangerous one in professional life: a message that cheerfully
confirms attendance at a funeral, with a casserole, before
the sender notices and corrects it to the meeting, twice,
in capitals, and then blames the ducking phone. The comedy
is the escalation: one wrong word, one worse rescue, and a
final apology that is itself one letter from disaster,
which the recipient understood perfectly and framed anyway.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Happy to confirm I'll bring the casserole to the funeral "
    "— I mean the MEETING, the meeting, sorry, ducking phone."
)

# The casserole was, in the end, brought to the meeting.
# Morale improved. The phone has been placed on a watchlist.
CASSEROLES_REDEPLOYED = 1


def render_entry() -> str:
    """Return the line exactly as it was sent, regrettably."""
    return ENTRY_TEXT


def one_line_fail(text: str) -> bool:
    """Confirm the line is one line under 200 characters."""
    return "\n" not in text and len(text) < 200


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_line_fail(text), "one line, under 200 characters"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
