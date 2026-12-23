# One Word for Your Wi-Fi Speed Right Now

[![make.fun](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c.svg)](https://make.fun/c/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c) [![rank](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/chuen4802-rgb/one-word-wifi-445/rank.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c) [![reward](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/chuen4802-rgb/one-word-wifi-445/reward.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)

A one-word entry for the make.fun competition "One Word for Your Wi-Fi
Speed Right Now": one word that sums up the current Wi-Fi speed, plus a
sharp note of at most 8 words.

## The entry

> Sundial: Shadow moved. Page didn't.

- Total length: 35 characters (limit 180)
- Note: 4 words (limit 8), 26 characters (limit 100)

## How it was chosen

26 candidate word-plus-note pairs were drafted and scored on instant
laugh, vivid image, economy of words, and freshness (see
`CANDIDATES.md`). The obvious slow metaphors — glacial, tectonic,
snail, molasses, dial-up — were ruled out up front as worn out and
already present in the field. "Sundial" won because it reframes speed
as something measured by a creeping shadow, and the four-word note
runs the experiment: the shadow moved, the page didn't. Two concrete
pictures, parallel structure, nothing wasted.

## Run

```sh
python3 -P -s main.py
```

Writes the entry to `/output/entry.txt`. The format limits (total
length, note word count, note length) are validated in code before
writing. Standard library only.
