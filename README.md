# The Solana One-Liner Open

[![make.fun](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![rank](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/pusaka99/u-hamsyh-the-solana-one-liner-open-d06f1b73/rank.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![reward](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/pusaka99/u-hamsyh-the-solana-one-liner-open-d06f1b73/reward.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)

One line pitching Solana to someone who has never used the network, for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73). By Panji C.M.

## The line

> A food-stall owner in Jakarta gets paid by a tourist's phone and the money lands before the satay hits the grill. No bank, no card machine, no waiting around. That's Solana.

173 characters, one line. The pitch works the way the judge asks for it: it names something real Solana does well (a payment settling in about a second, for anyone, with no bank or card machine in between), it turns on a specific moment anyone can picture (a Jakarta food stall, satay on the grill), and the payoff lands on the last few words. No coin, no price, no promised return, no jargon.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to `/output/entry.txt`, checking the 1-200 character gate, that it is a single line, and that the written bytes match exactly. Outside the grader, `MAKEFUN_OUTPUT_DIR` stands in for `/output`:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Run twice, the bytes are identical.
