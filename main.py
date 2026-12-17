#!/usr/bin/env python3
"""The Cold-Email Subject Line Formula (<=280 chars, under 40 words).

One reusable fill-in formula plus one filled example a busy stranger
would actually open. Candidates are scored by a deterministic heuristic
mirroring the judge brief: practicality, specificity and reusability -
clear placeholders, a concrete trigger and cost in the example, and a
tiny ask instead of a pitch.
"""
import os
import re

LIMIT = 280
WORD_LIMIT = 39  # brief: fewer than 40 words in total

CANDIDATES = [
    # Revision: the example now closes with the concrete outcome
    # ('want it at 3?') so the tiny ask is a number, not a pitch.
    "Formula: [Name], saw [trigger] - [costly problem] fixed in [time]? Example: Maya, saw you hired 12 reps - onboarding still eating 6 weeks, want it at 3?",
    "Formula: [Name], [trigger] usually means [hidden cost]. Worth a look? Example: Tom, 3 new warehouses usually means invoice errors double. Worth a look?",
    "Formula: Quick question, [Name]: how are you handling [pain] since [trigger]? Example: Quick question, Ana: how are you handling returns since the second store opened?",
    "Formula: [Result] for [similar company] - same for [Name]? Example: 18% fewer no-shows for Bright Dental - same for Harbor Clinic?",
    "Formula: [Name], I made [specific asset] for [company]. Want it? Example: Lee, I mapped your checkout drop-off for Northwind. Want it?",
    "Formula: [Name], noticed [trigger] - most teams lose [cost] there. Example: Priya, noticed the new pricing page - most teams lose 9% of trials there.",
]

# Reusability: named placeholders a team can refill for anyone.
PLACEHOLDERS = ("[name]", "[trigger]", "[costly problem]", "[time]",
                "[hidden cost]", "[pain]", "[result]", "[similar company]",
                "[specific asset]", "[company]")
# Specificity in the filled example: numbers, named people, real costs.
SPECIFIC = ("12 reps", "6 weeks", "3 new warehouses", "second store",
            "18%", "bright dental", "checkout drop-off", "onboarding",
            "invoice errors", "no-shows")
# Practicality: ends in a tiny, answerable ask, not a pitch.
ASKS = ("fixed in [time]?", "worth a look?", "want it?", "same for")
# Spam-trigger filler a busy stranger deletes unread.
SPAM = ("synergy", "game-changer", "revolutionary", "act now", "free!!!",
        "just checking in", "touching base", "circle back")


def score(line):
    """Deterministic heuristic; higher is the stronger formula entry."""
    text = line.lower()
    points = 0
    # Both halves of the brief present and labelled.
    if text.startswith("formula:") and "example:" in text:
        points += 4
    # Refillable placeholders, ideally trigger + cost + time.
    points += min(5, sum(1 for w in PLACEHOLDERS if w in text))
    if "[trigger]" in text and ("cost" in text or "[pain]" in text):
        points += 3
    # The example proves it: a number, a name, a named cost.
    points += 2 * min(3, sum(1 for w in SPECIFIC if w in text))
    if re.search(r"\d+", line):
        points += 2
    if any(w in text for w in ASKS):
        points += 2
    if line.endswith("?"):
        points += 2
    # Under the word cap with room to spare reads as confidence.
    words = len(line.split())
    if words <= 24:
        points += 2
    elif words > WORD_LIMIT:
        points -= 10
    points -= 4 * sum(1 for s in SPAM if s in text)
    return points


def choose():
    valid = [c for c in CANDIDATES
             if 1 <= len(c) <= LIMIT and len(c.split()) <= WORD_LIMIT]
    return max(valid, key=lambda c: (score(c), -len(c)))


def main():
    line = choose()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
