# Candidate scoring

Judge rubric, most important first:
1. Funny excuse for running late today, standalone, joke lands without context.
2. Unexpected turn, not traffic / oversleeping / broken alarm.
3. Memorable and quotable, repeated the same day.
4. Vivid and specific small scene.
5. Tight single sentence, every word earns its place.

Gate: UTF-8, 1-200 characters, not only whitespace, written to /output/entry.txt.

Scores are out of 5 per criterion, weighted in rubric order (criterion 1 breaks ties).

| # | Candidate | 1 Funny excuse | 2 Unexpected | 3 Quotable | 4 Vivid | 5 Tight | Total |
|---|-----------|---------------|--------------|------------|---------|---------|-------|
| A | Sorry I'm late: my cat sat on my shoes, and in this house that counts as a court order. | 5 | 5 | 5 | 5 | 5 | 25 |
| B | I got stuck behind a man teaching his toddler to parallel park, and honestly, the kid was doing great. | 4 | 4 | 4 | 5 | 3 | 20 |
| C | I was ready on time, but my reflection looked so tired I had to sit us both down for a talk. | 4 | 5 | 4 | 3 | 4 | 20 |
| D | The elevator stopped at every floor to collect people who, like me, had also lied about leaving five minutes ago. | 4 | 4 | 5 | 4 | 3 | 20 |
| E | I followed a shortcut my grandfather swore by in 1974, and the road has since become a farmers market. | 4 | 5 | 3 | 5 | 4 | 21 |
| F | My GPS said "recalculating" so many times I took it as life advice and sat in the driveway reflecting. | 3 | 4 | 4 | 4 | 3 | 18 |
| G | I waved back at someone who was not waving at me and had to move to a new neighborhood. | 3 | 5 | 5 | 4 | 4 | 21 |
| H | My houseplant finally bloomed this morning and I felt it deserved a witness. | 3 | 5 | 3 | 4 | 5 | 20 |

Notes:
- B is traffic-adjacent ("stuck behind"), which criterion 2 explicitly penalises.
- G is quotable but the lateness logic is a stretch (moving house takes longer than a commute), weakening criterion 1.
- E is vivid but needs the 1974 setup, so it lands slower on first read.
- A wins every criterion: the cat-on-shoes scene is instantly visual, the "court order" turn is unexpected and quotable, and it is one tight sentence well under the 200-character gate.

Chosen line: candidate A (87 characters, single sentence, inside the 1-200 gate).
