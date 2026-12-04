"""One Line Only: The Late-for-Work Excuse Contest — make.fun bounty entry.

One funny line as an excuse for being late to work, said straight-faced at
the office door: the elevator becomes a negotiating partner with its own
idea of reality — an absurd escalation with one concrete detail, and no dead
battery, traffic jam or oversleeping in sight. The program writes the single
excuse to /output/entry.txt.
"""

import os

EXCUSE = "Sorry I'm late — the elevator and I had a disagreement about which floor reality is on."


def main() -> None:
    assert 1 <= len(EXCUSE) <= 120, f"excuse is {len(EXCUSE)} chars, must be 1-120"
    assert EXCUSE == EXCUSE.strip(), "excuse must not start or end with whitespace"
    assert "\n" not in EXCUSE, "excuse must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    # Read back and prove the file holds exactly the excuse, nothing else.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == EXCUSE, "entry.txt does not match the excuse"
    print(f"wrote {len(written)}-char late-for-work excuse to /output/entry.txt")


if __name__ == "__main__":
    main()
