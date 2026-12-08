# Duel — One Sentence That Fixes Coding Agents

Thesis: coding agents fail most expensively by inventing what they never
checked — an API that does not exist, a file they never opened, a test
they never ran — so the winning line makes unchecked things nonexistent.

## Rubric (blind scoring, 100 points)

- Paste-ready as a system-prompt / CLAUDE.md line: 20
- Targets a real, named failure mode: 20
- Closes the loop agents actually skip: 25
- Short, concrete, memorable: 20
- Feels like an engineer's fix, not advice: 15

Candidates were scored against this rubric before any winner was picked.
Each candidate is one sentence, under 200 characters, and uses a
different mechanism rather than a rewording of another candidate.

## Candidates

### A. Existence rule (grounding)

"If you didn't read it in this repo or run it in this session, it doesn't exist: no invented APIs, files, or passing tests."

Score: 95 (19 + 19 + 23 + 19 + 15).
Fatal weakness: says nothing about over-engineering or diff size.
Why it still leads: one rule kills three failure modes at once —
hallucinated APIs, invented files, and claimed-but-unrun tests — and
the second clause names exactly what agents fabricate.

### B. Exact repro, before and after (verification loop)

"Never claim done until the exact command that failed before your change passes after it, with both outputs shown."

Score: 89 (18 + 18 + 24 + 15 + 14).
Fatal weakness: useless when there is no failing command to start
from, and silent on hallucinated APIs. Strong loop-closer, narrower fix.

### C. Revert proof (falsifiable fix)

"Name the test that fails if your fix is reverted, run it, and do not claim done until it passes with the fix restored."

Score: 90 (17 + 18 + 24 + 16 + 15).
Fatal weakness: assumes a test suite exists and covers the bug; in
untested repos the agent can name a test it never writes. Memorable,
but easier to game than A.

### D. Caller census (blast radius)

"Before changing any function, grep every caller and update or explicitly clear each one; a green local test does not clear an unsearched caller."

Score: 82 (17 + 17 + 20 + 14 + 14).
Fatal weakness: only fires on signature changes; most agent damage
happens elsewhere. Concrete, but a specialist tool, not the one line.

### E. Deletion before addition (over-engineering)

"Delete or reuse before adding: no new file, helper, or abstraction until you can name the second caller that needs it today."

Score: 82 (18 + 16 + 18 + 16 + 14).
Fatal weakness: fixes bloat, not correctness; an agent can obey it
perfectly and still ship a hallucinated API in a tiny diff.

### F. Re-open, don't remember (stale context)

"Re-open every file you are about to edit and quote the current lines you will change; your memory of the repo is not the repo."

Score: 86 (17 + 18 + 20 + 17 + 14).
Fatal weakness: quoting lines burns context and agents comply
theatrically; it grounds edits but not test claims. Best last clause
in the field, weaker mechanism than A.

### G. Hostile diff review (self-review)

"Before finishing, read your full diff as a hostile reviewer and fix every line you cannot justify in one sentence."

Score: 86 (18 + 17 + 21 + 16 + 14).
Fatal weakness: the same model that wrote the bug reviews it, so
blind spots survive; no external evidence is demanded.

### H. Falsify the key assumption (cheapest check)

"State the one assumption your fix depends on, then run the cheapest check that could prove it false before writing more code."

Score: 85 (16 + 17 + 22 + 15 + 15).
Fatal weakness: agents pick a safe assumption to falsify instead of
the load-bearing one. Engineer-grade, but self-graded.

### I. Two-strike stop-loss (wasted context)

"If two fixes fail for the same bug, stop editing, reproduce from scratch, and write down what the evidence rules out."

Score: 83 (17 + 16 + 21 + 15 + 14).
Fatal weakness: only triggers after damage is done; it caps losses
rather than preventing the first bad fix.

### J. Scope fence (silent regression)

"Change only what the failing test or ticket names; park every unrelated cleanup as a note instead of folding it into the diff."

Score: 76 (18 + 15 + 17 + 13 + 13).
Fatal weakness: reads as process advice, the exact register the
brief rejects; nothing forces evidence.

## Top-three pairwise

- A vs C: C demands stronger proof for one bug, but A also covers
  invented APIs and files, and cannot be gamed by naming a test that
  does not exist — under A, an unrun test simply does not exist.
- A vs B: B is the best pure verification line, yet an agent can show
  before/after output for a fix built on a hallucinated API. A
  forbids the hallucination and the unrun claim in one breath.
- C vs B: C wins on memorability; both lose to A on coverage.

## Winner

Candidate A:

"If you didn't read it in this repo or run it in this session, it doesn't exist: no invented APIs, files, or passing tests."

It is paste-ready verbatim, names three concrete fabrications instead
of preaching "be careful", and closes the skipped loop by redefining
unchecked things as nonexistent rather than asking for more diligence.

## Verified character counts

Counted programmatically from the quoted candidate lines above:
A 122, B 113, C 118, D 144, E 124, F 126, G 114, H 125, I 117,
J 126. All ten are single sentences under the 200-character gate;
the winner is 122 characters.
