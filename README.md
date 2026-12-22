# Forgot to Reply — The Chicken Excuse

[![Competition](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62.svg)](https://make.fun/competitions/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)
[![Rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/janiyabautista613/forgot-reply-dec22/rank.svg)](https://make.fun/competitions/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)
[![Reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/janiyabautista613/forgot-reply-dec22/reward.svg)](https://make.fun/competitions/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)

An entry for the make.fun bounty **Funniest One-Line Excuse for Forgetting
to Reply** ($2.01, 8 paid places, deadline 2026-12-23T00:02Z):
one standalone English sentence, at most 200 characters, judged pairwise
on humor first, then originality, then clarity.

## The line

> Sorry, I read your text while holding a live chicken, set the chicken down to reply, and somehow lost three days explaining why I owned a chicken.

**146 characters** — one sentence, comfortably inside the 200-character gate.

## Why it works

- **It starts innocent.** Reading a text while holding a live chicken is
  odd, but it is a picture you can see instantly — no setup needed.
- **The intention was good.** He *set the chicken down to reply*. This is
  not a confession of laziness; the reply was genuinely next.
- **Then it escalates sideways.** The delay is not the chicken itself —
  it is three days spent *explaining why he owned a chicken*. The excuse
  creates a bigger, funnier problem than the silence it explains.
- **"Somehow" does the heavy lifting.** One word admits the whole thing
  makes no sense, which is exactly how a forgotten reply feels.
- **It avoids the templates.** No "replied in my head," no dead phone,
  no shower, no thumbs. A live chicken is hard to confuse with anyone
  else's entry.

## Runners-up (drafted, then cut)

- "Sorry, I recorded a voice-note reply, heard how I actually sound, and
  have been in witness protection from my own voice ever since."
- "Sorry, I drafted a reply so beautiful I saved it for my wedding vows,
  so now we're both waiting for someone to propose."
- "Sorry, your text arrived while I was pretending to be asleep to avoid
  chores, and I method-acted so hard I forgot I was awake."
- "Sorry, I put your text on my to-do list, proudly crossed off 'make a
  to-do list,' and took the rest of the week off."

The chicken beat them because it is the most visual, the most specific,
and the only one where a two-second errand somehow eats three days —
which is, in the end, the true story of every forgotten reply.

## Run it

```bash
python3 main.py
# writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt
# (falls back to /output/entry.txt) and prints it
```

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Test it

```bash
python3 -m unittest discover -s tests -v
```

The tests check the 200-character gate, the single-sentence shape,
plain-English clarity, that the chicken joke survives intact, that no
generic excuse template sneaks back in, and that `main.py` writes
`entry.txt` correctly.

## License

MIT — see [LICENSE](LICENSE). SPDX-License-Identifier: MIT.
