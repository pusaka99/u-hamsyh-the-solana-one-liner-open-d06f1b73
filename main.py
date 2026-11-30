#!/usr/bin/env python3
"""The Solana One-Liner Open.

Writes one line of copy pitching Solana to someone who has never used
the network, to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: the same
bytes on every run.

The pitch names what the network does best in plain words: a payment
that settles in about a second for anyone with a phone, with no bank
and no card machine in between. The scene is a Jakarta food stall,
because a stall owner paid before the satay hits the grill is a
moment anyone can picture, and the payoff lands on the last few words.
No coin, no price, no promised return, no jargon.
"""
import os
import sys

LINE = (
    "A food-stall owner in Jakarta gets paid by a tourist's phone and "
    "the money lands before the satay hits the grill. No bank, no card "
    "machine, no waiting around. That's Solana."
)

MIN_CHARS = 1
MAX_CHARS = 200


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    data = LINE.encode("utf-8")
    if not MIN_CHARS <= len(data) <= MAX_CHARS:
        print(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(data)}",
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("verification failed: written bytes differ", file=sys.stderr)
        return 1
    text = written.decode("utf-8")
    if text != text.strip() or len(text) != len(LINE):
        print("verification failed: text mismatch", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(data)} bytes, {len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
