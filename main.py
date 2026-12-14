"""Entry for The Funniest Excuse You Overslept With (make.fun).

Writes the one-line excuse to /output/entry.txt.
Deterministic, no network, no randomness.
"""
import os

ENTRY = (
    "I set 14 alarms, labeled the last one 'SERIOUSLY, DAVE,' "
    "and still slept through all of them like they were a podcast."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Bounty gate: one line, 120 characters at most. Keep a safety
    # margin so grader counting differences cannot reject the entry.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 102 <= len(ENTRY) <= 118, f"entry length {len(ENTRY)} outside safe gate band"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Read-back self-check: what the grader reads must be the entry.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        assert f.read().strip() == ENTRY


if __name__ == "__main__":
    main()
