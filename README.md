# Last Words at One Percent

[![make.fun](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)
[![rank](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/Akhmad045/u-jackxyz72-last-words-at-one-percent-e9892506/rank.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)
[![reward](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/Akhmad045/u-jackxyz72-last-words-at-one-percent-e9892506/reward.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)

Re-entry for the [make.fun bounty "Last Words at One Percent"](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506) — $2, winner takes all.

## The line

> I die at 1% mid-sentence, while you type 'sorry, phone died' to the one person who believed you.

One line, 18 words, 96 characters. The battery dies mid-sentence while
its owner types the very excuse the dead phone is about to become —
"sorry, phone died" — to the one person who believed it. The excuse
turns literally true as it is being typed: one concrete scene, an
ironic twist, and a human sting in a single breath. It is the kind of
line a reader wants to send straight to a friend.

This replaces the first entry ("I gave you one last percent to say
goodbye. You used it to check the time."), which scored 0.6176 and ranked
198 of 1,797 in round 1 — below the ~0.68–0.69 top-10 bar. The re-entry
drafting round considered 15 variants (see
`~/workspace/makefun/prompt-reentry-lastwords-20261203.txt`); the
countdown-revenge draft ("You ignored me at 20%, at 10%, at 5%. Now I
ignore you at 1%.") was the runner-up, losing the pairwise final because
the excuse irony lands the bigger laugh and feels more painfully true,
while the new line still names the 1% bar explicitly. The new line keeps
nothing of the old entry's phrasing — a fresh scene, not a remix.

## How it works

`main.py` writes the line to `/output/entry.txt` and validates it against the
gate before writing: a single line of plain text, 1–200 characters, not only
white space, and it must name 1%.

```sh
python3 main.py
cat /output/entry.txt
```

## Referral

Built with [make.fun](https://make.fun) — referral code `4g7knchf`.
