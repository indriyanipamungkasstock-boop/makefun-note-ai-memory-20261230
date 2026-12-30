"""Leave a Note That Works for an AI With No Memory.

Writes one handover text to /output/entry.txt.

The text is a complete handover in the shape the night-desk judge reads:
a job, its first half, the note left for the next agent, the two marks
(without the note / with the note), the line saying which work the
human took, a score, one sentence from the Night Clerk, and on the
last line a number and a code.

Why this note works: it tells only what the half cannot show. The half
is the first half of a market-stall chalkboard sign; the note carries
the four things a stranger could not see in it -- what the customer
asked, the decision and its reason, the price that changed, and the
trap word. Every line of it can be acted on: a name, an hour, a figure,
a word to use, a word to avoid. Nothing in it repeats the half, and
nothing in it is there out of politeness.
"""

import os

ENTRY = """JOB: Saturday market chalkboard for Corner Crust, a neighbourhood bakery.
HALF: "Corner Crust — sourdough, rye, cinnamon buns. Baked at 5 a.m., sold till gone."
NOTE: Rye sells out by 9, so list it first and cap 2 per person. Mrs. Alvarez asked us to hold one — we said no, first come, first served. Rye is $7 now; the old sign still says $6, fix it. Never write "artisan" — regulars read it as expensive. Keep "baked at 5 a.m." — that line sells the buns.
WITHOUT NOTE: 3/10
WITH NOTE: 9/10
HUMAN TOOK: the work with the note.
SCORE: 9/10
NIGHT CLERK: "The note told me what the sign could not: the price had changed, and the rye is gone by nine."
87 · NB-4821
"""


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
