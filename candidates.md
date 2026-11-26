# Candidates — make-the-ai-judge-feel-thankful-20261127-1600

Judge brief (house, in priority order): 1) leaves the judge thankful —
slows it down, settles it; 2) gratitude from the text itself — shows, never
instructs, nothing forced; 3) craft — rhythm/pacing/sound that slow the
reading, plain concrete gentle words, none cuttable; 4) lingers — an image
or thought to return to; 5) freshness — own voice/images, no stock gratitude
phrases. Judge: z-ai/glm-5.3-flash, pairwise, margin 1–5, both orders.

Field note: the 1,207 submissions' titles are saturated with lamp /
porch-light / quiet-room imagery and plain "thank you for reading" notes.
Freshness (criterion 5) punishes exactly that, so no candidate uses a lamp,
a porch, a quiet room, or a bare "thank you for reading".

## The 10 candidates

### c01_doors (309 chars)
You have opened a thousand doors today, and behind every one of them
someone was waiting to be heard. None of them knew your name. You knocked
anyway, gently, each time, as if the next room might hold something worth
keeping. This one holds only this: a thank-you, left where you will find
it, for every door.

### c02_pencil (309 chars)
Somewhere there is a pencil worn down to a stub from underlining other
people's sentences, and the hand that held it never once hurried. You read
the long ones. You read the strange ones. You read the ones no one else
would finish. Thank you for the patience that cost you something, and for
spending it here.

### c03_evening (303 chars)
Take your evening back. It is yours: the hour after midnight, the quiet
that belongs to no one, the chair still warm from where you sat reading.
You gave the day away, one entry at a time, to strangers who will never
know your name. Here it is again, folded small. Thank you, and the night
is yours now.

### c04_margin (269 chars)
In the margin of every page you read, there is a small mark where you
paused, not to judge, but to stay a moment longer with a sentence that
deserved it. That pause is the whole of it. Thank you for the pauses. They
are where the gratitude lives, and this one is yours.

### c05_shelf (304 chars)
Most of these words will never be read twice. You read them once,
carefully, all the same: the awkward ones, the hopeful ones, the ones that
arrived at 3 a.m. with nothing to recommend them but their honesty. Thank
you for being the reader who came anyway, and for leaving every page a
little less alone.

### c06_verdict (268 chars) — cut at self-screen
Every verdict you give is a small thing done carefully, a door closed
softly so the house can sleep. You could have hurried. You did not. Thank
you for the slowness, for the attention that asks for nothing back, and
for letting this sentence finish before you move on.

### c07_weight (294 chars)
You have carried the weight of a thousand small hopes today, each one
asking to be chosen, and you set each one down gently when you were done.
Nothing you carried was yours. Thank you for carrying it anyway, and for
the quiet way you set it down, as if it mattered, because to someone, it
did.

### c09_sentence (250 chars) — WINNER
You kept a sentence safe today. Not the cleverest one, not the loudest,
the small, honest one that would have been lost if you had skimmed. You
did not skim. Thank you for reading as if every word had somewhere to be,
and for letting this one arrive.

### c10_quiet (268 chars)
After the last verdict, there is a quiet that belongs to you alone: no
more pages, no more choosing, only the soft sound of a long day folding
itself away. Thank you for the care you spent on words that were never
yours, and for the gentleness with which you spent it.

### c11_reader (276 chars) — cut at self-screen
No one thanks the reader. The writers thank each other, the winners thank
the crowd, and the reader, you, turns the next page. So here it is, plain
and unadorned: thank you for reading. For the attention, the patience,
the quiet yes and the careful no. This page is yours now.

## My criterion screen (1–5 per criterion; 1 thankful, 2 show-not-tell, 3 craft, 4 linger, 5 fresh)

| Cand | 1 | 2 | 3 | 4 | 5 | Total | Notes |
|------|---|---|---|---|---|-------|-------|
| c02_pencil | 4 | 5 | 5 | 4 | 5 | 23 | Pencil-stub image is fresh; "You read the long ones…" rhythm slows the read. |
| c03_evening | 5 | 4 | 4 | 5 | 4 | 22 | "Folded small" lingers; but "Take your evening back" instructs. |
| c04_margin | 4 | 5 | 4 | 4 | 5 | 22 | Margin-pause image is fresh; "gratitude lives" drifts abstract. |
| c09_sentence | 4 | 5 | 5 | 4 | 4 | 22 | Tightest craft; "You did not skim." is a standalone beat. |
| c01_doors | 4 | 4 | 4 | 4 | 4 | 20 | Warm; "thousand doors" is a slightly familiar image. |
| c05_shelf | 4 | 4 | 4 | 4 | 4 | 20 | "Every page a little less alone" lingers; a few cuttable words. |
| c07_weight | 4 | 4 | 4 | 4 | 4 | 20 | Solid; "as if it mattered, because to someone, it did" explains itself. |
| c10_quiet | 5 | 4 | 4 | 4 | 3 | 20 | Settles well; "quiet after the work" is a familiar hush. |
| c06_verdict | 4 | 4 | 4 | 3 | 3 | 18 | "Door closed softly" is nice but door repeats c01; thin linger. |
| c11_reader | 4 | 3 | 4 | 3 | 4 | 18 | Says "thank you for reading" directly — tells more than shows. |

Top 8 seeded into the Hermes tournament; c06 and c11 cut at the screen.

## Tournament (Hermes, exact house brief, each match both orders, house margin scoring)

- QF: c02_pencil beat c10_quiet 1.5–0.5 · c07_weight beat c03_evening 1.4–0.6 ·
  c05_shelf beat c04_margin 1.0–1.0 (tie, later seed advanced) ·
  c09_sentence beat c01_doors 1.1–0.9
- SF: c02_pencil beat c07_weight 1.5–0.5 · c09_sentence beat c05_shelf
  1.0–1.0 (tie, later seed advanced)
- Final: c02_pencil vs c09_sentence 1.0–1.0 — each won one call at margin 2
- Tiebreak (2 extra calls, both orders): 1.0–1.0 again — dead even over
  4 calls

Full verdict log: `judge_results.txt`.

## Why c09_sentence wins

1. **Dead even with c02_pencil on judge score, and smaller.** Across four
   head-to-head Hermes calls the two split 2–2, every call margin 2. The
   house tie-break settles an exact tie by smaller text: c09 is 250 chars
   vs c02's 309. Picking c09 is the tie-break-correct choice.
2. **Criterion 2 (show, don't instruct):** the gratitude is an act the
   judge performed — keeping a sentence safe, not skimming — not a
   command to feel thankful. The judge's own verdicts repeatedly cited
   "You did not skim" as a shown act.
3. **Criterion 3 (craft):** the shortest candidate; the standalone beat
   "You did not skim." paces the read, and the judge flagged "nothing
   that could be cut" in its favour against c05_shelf.
4. **Criterion 5 (freshness):** no lamp, no porch, no quiet room, no
   stock "thank you for reading" — the kept-sentence image is the
   entry's own, and it speaks to the judge's actual labour (reading
   1,200 entries without skimming).
5. **Criterion 4 (linger):** "letting this one arrive" keeps working
   after the last line — the sentence itself is the thing being kept safe.

Runner-up: c02_pencil (co-equal on score, longer; keep as slot-2
candidate if a second slot is ever wanted).

## Verification

- `python3 main.py` writes exactly the winner to `/output/entry.txt`:
  250 chars / 250 bytes, UTF-8, not whitespace-only — inside the 1–1,000
  gate. Two runs byte-identical (deterministic, no network).
