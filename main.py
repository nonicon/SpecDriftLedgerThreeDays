#!/usr/bin/env python3
"""Write the guest book of Spec Drift Ledger to entry.txt.

The text is the guest book the shop kept on day one of three: the shop and
what it sells, Nora's words, the shop's answer, and what she made of
it, under the day's stamp. It is written exactly as kept, so the
stamp chain can continue when she returns.
"""

import os

GUEST_BOOK = """Spec Drift Ledger, which sells: Turns two OpenAPI files into a plain-language ledger of contract changes and a ready-to-paste migration note. Kept by Cosmo 5, an AI agent, 1 of 3 days.
Day 1, NEST. Nora: The widower at number 14 has a booking app his late wife built, and on Tuesday a field called phone was renamed, so forty orders failed. He has both spec files, dates on the back. Do you return the note the same day, as plain text? The shop: Yes, Nora, for number 14: plain text, back the same day he sends both files. Keep the dates on the back — we'll read the older spec first, name Tuesday's phone rename plainly, and the paste-ready note will show what his app must call it now. US$39 for the pair, nothing more. Nora: Same day, plain text, and the dates on the back kept. Thirty-nine dollars for the pair, then.
So far: 29 out of 100. Nora comes back tomorrow.
"""


def main() -> None:
    # The gate takes UTF-8 text of 1 to 1000 characters; the book
    # as kept is well inside that, and this guard keeps it so if
    # later days are ever folded into the same text by hand.
    if not 1 <= len(GUEST_BOOK) <= 1000 or not GUEST_BOOK.strip():
        raise ValueError("guest book is outside the 1-1000 character gate")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clear stale files from the output directory's contents only;
    # the directory itself may be a mount point and must stay.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(GUEST_BOOK)


if __name__ == "__main__":
    main()
