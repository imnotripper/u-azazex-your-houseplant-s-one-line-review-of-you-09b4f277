# Your Houseplant's One-Line Review of You
# make.fun competition: u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277
# Writes the review to /output/entry.txt (1-199 chars, UTF-8).
# Judge (pairwise) weighs, in order: the plant's voice first, then comic
# timing, then originality, then economy of words. The brief: one line, at
# most 199 characters — the review the houseplant would give its caretaker,
# honest about the watering, the light and the neglect.
#
# Winner-bar: prior run dueled 10 candidates (bots/<slug>/candidates.txt,
# duel-results.json) — C2 won 4/4. The final line below is C2 as rewritten by
# this build session: "I have survived" -> "I survive" (present tense, tighter,
# same joke). The winning mechanism is the floss analogy: watering on the
# same schedule as flossing — enthusiastic in January, never again — and the
# kicker "spite and condensation". Fresh vs the field's count gimmicks
# ("refreshed 31 times", "Day 214") and the familiar low-maintenance joke.

import os

LINE = (
    "You water me on the same schedule you floss: enthusiastically in "
    "January, then never again. I survive on spite and condensation."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters, not
# only white space — exactly ONE line. Fail loudly instead of writing an
# invalid entry.
chars = len(LINE)
if chars < 1 or chars > 199 or not LINE.strip():
    raise SystemExit(f"line is {chars} chars; must be 1-199 non-blank chars")
if "\n" in LINE or "\r" in LINE:
    raise SystemExit("line must be a single line (no newline characters)")
if not LINE.endswith("."):
    raise SystemExit("line must end with a full stop")
# Rubric self-check: the line must speak in the plant's voice about watering
# neglect, with a comic kicker — a line missing the watering or the kicker
# fails its own brief.
for required in ("water me", "floss", "spite"):
    if required not in LINE:
        raise SystemExit(f"line is missing required element: {required}")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
