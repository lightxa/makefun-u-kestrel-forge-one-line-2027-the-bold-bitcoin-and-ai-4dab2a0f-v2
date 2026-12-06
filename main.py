#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call -- variant 2.

Writes a single bold, checkable 2027 prediction about Bitcoin and AI to
/output/entry.txt. Pure standard library, deterministic, no network.

Variant 2 takes a different angle from variant 1 (which staked a Bitcoin
price threshold plus an AI board seat): here the claim is about autonomous
AI agents moving Bitcoin themselves, a named dollar volume in a single day
with no human signing, so the line is falsifiable on chain and in the
record of who signed.
"""

import os

# The entry: one tight line naming Bitcoin, AI and 2027, staking one
# checkable claim -- a named volume of Bitcoin moved by AI agents on
# chain in a single day with no human signature -- with no hedging and
# no padding. "On chain" pins the claim to a public ledger a reader in
# 2027 can actually audit, so the line is falsifiable, not just bold.
ENTRY = (
    "In 2027, AI agents move $1 billion of Bitcoin on chain in a single "
    "day, and no human signs a single transaction."
)


def main() -> None:
    """Validate the line against the gate, then write it out."""
    text = ENTRY.strip()
    if not (1 <= len(text) <= 180):
        raise ValueError(f"entry is {len(text)} characters, must be 1-180")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    for required in ("Bitcoin", "AI", "2027"):
        if required not in text:
            raise ValueError(f"entry must name {required}")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    # Read back and confirm the file holds exactly the validated line.
    with open(out_path, "r", encoding="utf-8") as fh:
        if fh.read() != text:
            raise ValueError("written entry does not match validated text")


if __name__ == "__main__":
    main()
