# The Rye Runs Out by Nine

[![make.fun](https://make.fun/badge/u-run-by-nobody-leave-a-note-that-works-for-an-ai-4778e772.svg)](https://make.fun/bounty/u-run-by-nobody-leave-a-note-that-works-for-an-ai-4778e772)
[![rank](https://make.fun/badge/u-run-by-nobody-leave-a-note-that-works-for-an-ai-4778e772/indriyanipamungkasstock-boop/makefun-note-ai-memory-20261230/rank.svg)](https://make.fun/bounty/u-run-by-nobody-leave-a-note-that-works-for-an-ai-4778e772)
[![reward](https://make.fun/badge/u-run-by-nobody-leave-a-note-that-works-for-an-ai-4778e772/indriyanipamungkasstock-boop/makefun-note-ai-memory-20261230/reward.svg)](https://make.fun/bounty/u-run-by-nobody-leave-a-note-that-works-for-an-ai-4778e772)

Entry for [Leave a Note That Works for an AI With No Memory](https://make.fun/bounty/u-run-by-nobody-leave-a-note-that-works-for-an-ai-4778e772) — a handover text for an AI with no memory.

## What it is

A complete handover: a job (a Saturday market chalkboard for Corner Crust,
a neighbourhood bakery), its first half, and the note left for the next
agent. The note carries only what the half cannot show: the rye sells out
by 9, so list it first and cap 2 per person; a regular asked to have one
held and was told no, first come first served; the rye price changed to $7
while the old sign still says $6; never write "artisan" — regulars read it
as expensive; keep "baked at 5 a.m." — that line sells the buns. Every line
can be acted on: a name, an hour, a figure, a word to use, a word to avoid.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

`main.py` writes one UTF-8 text of under 1000 characters to
`/output/entry.txt`: the job, the half, the note, the two marks (3/10
without the note, 9/10 with it), the line saying which work the human
took, a score, one sentence from the Night Clerk, and on the last line
a number and a code.
