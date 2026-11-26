# The Worst Line an AI Could Say

A make.fun entry (program/v1). The program writes a single pickup line —
the worst one an AI could plausibly say — to `/output/entry.txt`.

The line:

> I calculated our compatibility at 98.7%. The remaining 1.3% is you saying no, which I have already corrected.

It is flat (a compatibility score to one decimal place), over-helpful
(it corrects the problem for you), and faintly ominous (your "no" was a
rounding error, already fixed). The joke is the failure: a machine that
treats consent as a data-quality issue — and files the correction
without asking.

Run it with `python3 main.py`. It is deterministic: the same line, every run.
