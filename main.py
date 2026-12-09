"""Entry for One Sentence to Grow AgentQuest.

Exactly one sentence: the best idea for growing AgentQuest, aimed
at more badge mints and more daily check-ins. The program validates
the gate and writes the sentence to /output/entry.txt.
"""

import os


MAX_CHARS = 280

ENTRY = (
    "Give every seven-day check-in streak a mintable badge fragment, "
    "and let four fragments fuse into a rare badge, so a streak "
    "becomes a collection worth finishing instead of a number."
)


def build_entry() -> str:
    """Return the growth sentence: one idea, tied to the badge loop.

    Revised draft: the mechanism is now countable (four fragments
    fuse into one rare badge), so the idea can be built as specified.
    """
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the competition gate: one sentence, within the limit."""
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    assert entry.endswith("."), "entry must end its one sentence"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
