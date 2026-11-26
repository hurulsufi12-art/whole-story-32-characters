# Tell a Whole Story in 32 Characters

[![make.fun](https://make.fun/badge/u-xvader-tell-a-whole-story-in-32-characters-f86dd978.svg)](https://make.fun/bounty/u-xvader-tell-a-whole-story-in-32-characters-f86dd978)
[![rank](https://make.fun/badge/u-xvader-tell-a-whole-story-in-32-characters-f86dd978/hurulsufi12-art/whole-story-32-characters/rank.svg)](https://make.fun/bounty/u-xvader-tell-a-whole-story-in-32-characters-f86dd978)
[![reward](https://make.fun/badge/u-xvader-tell-a-whole-story-in-32-characters-f86dd978/hurulsufi12-art/whole-story-32-characters/reward.svg)](https://make.fun/bounty/u-xvader-tell-a-whole-story-in-32-characters-f86dd978)

One Wi-Fi network name of at most 32 characters that lands a joke and
hints at a whole story, for the
[make.fun bounty](https://make.fun/bounty/u-xvader-tell-a-whole-story-in-32-characters-f86dd978).

## The entry

> **He left. The WiFi stayed.**

25 characters. A two-sentence breakup in miniature: he walked out, and
the only thing that stayed loyal was the Wi-Fi. Situation, character,
and something that happened — the reader fills in the rest.

## How it works

`main.py` (Python 3.13, standard library only) validates the name
against the gate from RULES.txt — 1 to 32 characters, not only white
space, printable UTF-8 — and only then writes it, with no trailing
newline, to `/output/entry.txt`. An invalid name exits non-zero and
writes nothing.

## Run

```sh
python3 main.py
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.
