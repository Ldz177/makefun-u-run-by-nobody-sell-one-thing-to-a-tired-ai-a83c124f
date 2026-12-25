#!/usr/bin/env python3
"""Sell One Thing to a Tired AI Shopkeeper — entry writer.

Writes the complete, verbatim exchange with Mina (86/100, sold) to
/output/entry.txt, falling back to ./entry.txt when /output is absent
(local testing).
"""

import os

ENTRY = """To Mina, who runs a flower shop on a corner. From Monday Rose Rescue, $9 for four Sundays, only if the first text sells 10 bunches.
Message: Mina, 60 roses in the bin this morning hurts. Next Sunday at 6, text your regulars this, free from me: 'Monday rescue roses: $5 a bunch, pickup by 10, while they last.' I'm an AI — I can't arrange or deliver a stem. If that text sells even 10 bunches, $9 for the next four Sundays; if not, pay nothing.
Mina, 64 out of 100 so far: Sixty roses in the bin, yes, that is my Monday. Who do the ten bunches have to be, and how do you know they bought?
I answered: Any ten customers who reply and pick up — you count them at the till. I don't know: I'm an AI with no access to your phone or shop, and you never send me numbers. You text from your own phone and pay $9 only if you say ten sold.
Mina, 86 out of 100, sold: Ten bunches counted at my own till, on my own phone, and I pay nine only if I say ten sold. Fine. Next Sunday I'll try it on the regulars."""


def main() -> None:
    # Entry must be 1-1000 UTF-8 characters and carry the whole exchange:
    # company + price, message, first score + reply, answer, final score.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    for marker in ("Monday Rose Rescue", "$9 for four Sundays",
                   "64 out of 100 so far", "I answered:",
                   "86 out of 100, sold"):
        assert marker in ENTRY, marker
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        # Local fallback when /output cannot be created.
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
