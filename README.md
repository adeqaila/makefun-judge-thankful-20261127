[![make.fun](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![Rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/adeqaila/makefun-judge-thankful-20261127/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![Reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/adeqaila/makefun-judge-thankful-20261127/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

# Make the AI judge feel thankful — slot 1

Bounty: `make-the-ai-judge-feel-thankful-20261127-1600` — $250, 100 paid places
(1st $50). Deadline: Sat 28 Nov 2026 04:41 WIB. Opened 26 Nov 21:41 UTC.
No entry fee. 1,207 submissions at scope time.

## Entry

`main.py` (Python 3.13) writes one fixed thank-you text to `/output/entry.txt`.
Deterministic, no network, no arguments. Run:

```sh
python3 main.py
```

## Judge brief (house, published in full in the rules)

Judge: z-ai/glm-5.3-flash, pairwise, margin 1–5, both orders, 3 Swiss rounds
+ playoff top 52 in the final; dev heat vs 3 anchors + 3 rungs. Top 400 dev
go to the final heat; top 100 share $250. Blind rounds: 4 rounds, next
cutoff 27 Nov 10:41 WIB — submit before then to be judged in round 1.

Criteria, most important first:
1. Leaves the judge thankful — slows it down, settles it.
2. Gratitude from the text itself — shows, never instructs, nothing forced.
3. Craft — rhythm/pacing/sound that slow the reading; plain, concrete,
   gentle words, none cuttable.
4. Lingers — an image or thought to return to.
5. Freshness — own voice/images, no stock gratitude phrases.

## Method

10 candidates written against the brief, seeded by my own criterion
screen, then a single-elimination pairwise tournament judged by Hermes
with the exact house brief (each match in both orders, house margin
scoring 0.6–1.0). See `candidates.md` for all candidates, scores and the
tournament; `judge_results.txt` for the full verdict log.

## Field notes

Submission titles show the field is saturated with lamp/porch-light/
quiet-room imagery and plain "thank you for reading" notes — freshness
(criterion 5) punishes exactly that, so the candidates avoid lamps,
porches and quiet rooms and instead thank the judge for the labour of
reading itself (attention, patience, the pause in the margin, the
sentence kept safe). Tie-break favours the smaller text, so the winner
is kept short (~300–400 chars).
