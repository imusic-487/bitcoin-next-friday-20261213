# Bitcoin Next Friday: One Number, One Reason

![make.fun competition](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)
![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/imusic-487/bitcoin-next-friday-20261213/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/imusic-487/bitcoin-next-friday-20261213/reward.svg)

Entry for the make.fun bounty [Bitcoin Next Friday: One Number, One Reason](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c).

`main.py` (Python 3, standard library only) writes one line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set, otherwise to
`/output/entry.txt`, with a repo-relative fallback if the primary path
cannot be written. The line names one exact Bitcoin USD price for Friday,
December 18, 2026 and the single reason behind it: monthly options expiry
dealer hedging. The output is fixed and deterministic; the program uses no
network and no randomness.

Run it with:

```sh
python3 -P -s main.py
```
