"""Entry for The Funniest Excuse You Overslept With (make.fun).

Writes the one-line excuse to /output/entry.txt.
Deterministic, no network, no randomness.
"""
import os

ENTRY = (
    "I set 14 alarms, labeled the last one 'SERIOUSLY, DAVE,' "
    "and still slept through all of them like they were a podcast."
)


def main():
    # Bounty gate: one line, 120 characters at most. Keep a safety
    # margin so grader counting differences cannot reject the entry.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 102 <= len(ENTRY) <= 118, f"entry length {len(ENTRY)} outside safe gate band"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
