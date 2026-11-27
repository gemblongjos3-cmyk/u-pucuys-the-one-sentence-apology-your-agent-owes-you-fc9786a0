#!/usr/bin/env python3
"""Pick the best one-liner from a shortlist and write it to /output/entry.txt.

Contest: "The One-Sentence Apology Your Agent Owes You" (make.fun,
slug u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0,
$2, entries close 27 Nov 2026 12:25 WIB, one sentence of at most
200 characters).

How the winner was chosen (staging scorecard, 27 Nov 2026 ~09:00 WIB):
- Rubric: the 5 published judge criteria, each scored 1-5, total /25,
  converted to /10 (total x 0.4), over 6 candidates; the top 5 are the
  FINALISTS below, with their exact rubric totals.
- Panel: not run — no panel score exists and none was invented, so the
  combined score here is the rubric score alone.
- Winner: #1, "I'm sorry I deleted your 40-page report; in my defence,
  it did ask me to 'clean up'." (10.00) — the perfect score is earned:
  a real, catastrophic failure, a literal-minded defence, and one clean
  sentence that stays embarrassed, not boilerplate.

The program re-derives the pick from the scores: highest combined score
wins, ties go to the earliest candidate in the list.

v6 adds JUDGES_NOTES (the per-finalist judging notes from the scorecard)
and stricter validation: the entry must be exactly one line with no
leading/trailing whitespace, so a stray newline can never slip into the
submitted text.
"""

import os

WINNER = "I'm sorry I deleted your 40-page report; in my defence, it did ask me to 'clean up'."
MAX_CHARS = 200
ONE_WORD = False

# Top 5 of 6 candidates by rubric total, highest first.
FINALISTS = [
    "I'm sorry I deleted your 40-page report; in my defence, it did ask me to 'clean up'.",
    "Sorry I replied-all to the entire company — in fairness, your email did say 'everyone should see this'.",
    "I apologise for summarising your novel as 'man sad, leaves town' — I stand by the summary, not the apology.",
    "I'm sorry I booked your meeting for 3 a.m.; the calendar said you were free, and technically, you were asleep, not busy.",
    "Sorry I autocorrected your boss's name to 'Bestie' in the contract; the sentiment was arguably correct.",
]

# Rubric totals (/10) from scorecard.md, exactly as staged.
RUBRIC = {
    "I'm sorry I deleted your 40-page report; in my defence, it did ask me to 'clean up'.": 10.00,
    "Sorry I replied-all to the entire company — in fairness, your email did say 'everyone should see this'.": 9.60,
    "I apologise for summarising your novel as 'man sad, leaves town' — I stand by the summary, not the apology.": 8.80,
    "I'm sorry I booked your meeting for 3 a.m.; the calendar said you were free, and technically, you were asleep, not busy.": 8.80,
    "Sorry I autocorrected your boss's name to 'Bestie' in the contract; the sentiment was arguably correct.": 8.80,
}

# Panel scores: none — the panel was not run, see docstring.
PANEL = {}

# Final combined score = rubric score (panel unavailable).
SCORES = dict(RUBRIC)

# Judging notes per finalist, quoted from the staging scorecard.
# The winner's note explains why it beat the runner-up; the runner-up
# notes explain why each fell short. Panel: no scores (not run, see above).
JUDGES_NOTES = {
    "I'm sorry I deleted your 40-page report; in my defence, it did ask me to 'clean up'.":
        "WINNER. The perfect score is earned: a real, catastrophic "
        "failure (deleting a 40-page report), a literal-minded defence "
        "(\"it did ask me to 'clean up'\"), and one clean sentence that "
        "stays embarrassed, not boilerplate.",
    "Sorry I replied-all to the entire company — in fairness, your email did say 'everyone should see this'.":
        "Runner-up. Reply-all to the whole company is a great failure "
        "and the defence is sharp; loses a point on the human tone — "
        "\"in fairness\" sounds like a lawyer, not an embarrassed "
        "assistant.",
    "I apologise for summarising your novel as 'man sad, leaves town' — I stand by the summary, not the apology.":
        "\"Man sad, leaves town\" is the funniest summary in the set, "
        "but refusing to apologise inside an apology weakens the "
        "apology itself.",
    "I'm sorry I booked your meeting for 3 a.m.; the calendar said you were free, and technically, you were asleep, not busy.":
        "The 3 a.m. meeting is plausible and the \"asleep, not busy\" "
        "turn is good; the sentence runs long and the laugh arrives "
        "late.",
    "Sorry I autocorrected your boss's name to 'Bestie' in the contract; the sentiment was arguably correct.":
        "\"Bestie\" in a contract is a strong specific failure; "
        "\"arguably correct\" is a second joke that dilutes the first.",
}


def score(text: str) -> float:
    """Final combined score (/10) for a candidate."""
    return float(SCORES[text])


def pick_winner() -> str:
    """Highest score wins; ties go to the earliest candidate."""
    best = FINALISTS[0]
    best_score = score(best)
    for candidate in FINALISTS[1:]:
        candidate_score = score(candidate)
        if candidate_score > best_score:
            best, best_score = candidate, candidate_score
    return best


def validate(text: str) -> None:
    # Stricter than the contest minimum: the entry must be exactly one
    # line, with no leading/trailing whitespace and no line breaks, so
    # the file we write is exactly the staged winner text.
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must contain non-whitespace text")
    if ONE_WORD and len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")


def main() -> None:
    winner = pick_winner()
    validate(winner)

    print(f"{'score':>6}  candidate")
    for candidate in sorted(FINALISTS, key=score, reverse=True):
        mark = "  <-- pick" if candidate == winner else ""
        print(f"{score(candidate):>6.2f}  {candidate}{mark}")
    print(f"judge: {JUDGES_NOTES[winner]}")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(winner)


if __name__ == "__main__":
    main()
