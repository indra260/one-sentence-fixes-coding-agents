# It Doesn't Exist Until You Read or Run It

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/indra260/one-sentence-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/indra260/one-sentence-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for the [make.fun bounty](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).

One sentence that fixes coding agents, chosen by a blind duel of ten
candidates built on ten different mechanisms (existence rule, exact
repro, revert proof, caller census, deletion-first, re-open-don't-
remember, hostile diff review, assumption falsification, two-strike
stop-loss, scope fence), each scored against the judge's rubric:
paste-ready, real failure mode, closes the skipped loop, short and
memorable, engineer's fix rather than advice. Full duel in `DUEL.md`.

## The sentence (122 characters)

> If you didn't read it in this repo or run it in this session, it doesn't exist: no invented APIs, files, or passing tests.

Paste it as-is into a system prompt or `CLAUDE.md`. It targets the
three fabrications that cost the most debugging time — hallucinated
APIs, invented files, and claimed-but-unrun passing tests — by
redefining anything unchecked as nonexistent, so the agent must read
or run before it can claim.

## Contents

- `main.py` — deterministic, dependency-free writer of the sentence
- `DUEL.md` — ten candidates, blind scores, fatal weaknesses, verdict
- `LICENSE` — MIT

## Run

```sh
python3 main.py
```

Writes the sentence as UTF-8 to `/output/entry.txt` (creating the
directory if needed), one line, 122 characters plus a trailing
newline. Repeated runs are byte-identical.
