#!/usr/bin/env python3
"""One line from a houseplant that has quietly given up.

Workshop notes
--------------
The brief rewards a plant that has *stopped trying*, not one begging for
water.  So the scoring below follows the judging order and then applies
penalties for the traps that make a line feel generic:

  1. given_up   -- surrender shown as an action/decision, not announced
  2. specific   -- a grievance only a houseplant could have (window light,
                   rotation, repotting, watering apps, being moved to vacuum)
  3. accused    -- the owner should recognise their own neglect in it
  4. deadpan    -- resigned and dry; no melodrama, no exclamation energy
  5. compact    -- one breath, comfortably inside the 160-character gate

Penalties (subtracted after the weighted score):
  * generic thirst ("water me", "I'm thirsty") -- every plant can say it
  * direct confession ("I've given up") -- tells instead of showing
  * pleading ("please") -- a plant that has given up no longer negotiates

The winning line earns its place on structure, not just totals: it opens
with a physical surrender (no longer leaning toward the window -- the one
thing a plant is supposed to do), hands the light to the replacement
plant, and closes by turning the owner's favourite compliment,
"low-maintenance", into a quiet threat with a deadline (March) and an
address ("in this house") that indicts the whole household routine.
The owner is accused without being addressed, which is colder -- and
funnier -- than a direct complaint.
"""

import os

# Each candidate: (line, given_up, specific, accused, deadpan, compact)
# Scores are 0-10 workshop judgements; see the penalty rules below for
# the automatic deductions applied on top of these.
CANDIDATES = [
    # Surrender as behaviour; the new plant is the accused owner's alibi.
    ("I've stopped leaning toward the window. Give the new plant the light — by March it'll know what 'low-maintenance' means in this house.", 10, 10, 10, 10, 9),
    # Previous favourite: same bones, slightly softer landing.
    ("I've stopped leaning toward the window. Let the new plant have the light — it'll learn what 'low-maintenance' means by March.", 10, 10, 10, 10, 8),
    # Strong, but the reminder gag is about the owner's phone, not the plant.
    ("Don't set another reminder. You've snoozed 'water fern' since March; at this point I'm committed to the bit.", 10, 10, 10, 8, 8),
    # Cold and specific; "warn guests about" blames the owner a beat less.
    ("Keep the curtain closed. I've made peace with the dust, the dark, and being the plant you warn guests about.", 10, 9, 8, 10, 8),
    # The audience of the new plant is a lovely touch; needs the owner more.
    ("No, don't water me now — the new plant is watching, and I don't want it getting ideas about this house.", 10, 10, 9, 10, 8),
    # Repotting refusal is pure surrender; "size I know" is the joke.
    ("Don't buy me a bigger pot; buy the new plant one and let me die in a size I know.", 10, 8, 8, 10, 9),
    # Rotation is a great specific grievance; the room insult drifts human.
    ("Please stop rotating me toward the light — I've seen the room, there's nothing in it worth growing toward.", 10, 9, 7, 10, 8),
    # Attention economy of dropped leaves; quiet, but no replacement plant.
    ("I've stopped dropping leaves where you'll notice. Sweeping was the most attention I got all spring.", 10, 9, 9, 10, 9),
    # Accusation lands hard; "resilient" praise is well observed.
    ("You named the new plant, gave it the window and a watering app — I get moved for vacuuming and called 'resilient.'", 8, 10, 10, 9, 7),
    # Thursday detail is specific and damning; a touch long-winded.
    ("You remembered my watering day again — it was Thursday, it's always been Thursday, please stop looking proud.", 7, 10, 10, 9, 7),
    # Brown leaf as protest sign; March again, but less final than the winner.
    ("Please stop telling guests I'm 'low-maintenance'; I've been holding this brown leaf since March to prove a point.", 9, 9, 10, 9, 8),
    # Ice-cube watering is a real owner crime; the ending wobbles.
    ("You gave the new plant a mister; I get the leftover ice from your drink, when you remember drinks exist.", 8, 10, 9, 9, 8),
    # Direct address is warmer than the winner's cold hand-off.
    ("Water me or don't, but stop apologizing to the new plant for how I look.", 8, 8, 9, 9, 10),
    # "Oh no" when company comes is painfully recognisable.
    ("You talk to the new plant every morning; to me you only say 'oh no' when company comes.", 8, 9, 9, 9, 8),
    # Swept leaves as mess: good grievance, surrender is implied only.
    ("I dropped three leaves this week and you swept them up like I'd made a mess on purpose.", 8, 9, 8, 9, 8),
    # Photosynthesize/resentment pun is cute rather than resigned.
    ("I'm not asking for the good window anymore; the new plant can have it, I'll just photosynthesize my resentment.", 10, 9, 7, 8, 8),
    # Control candidate: direct confession + generic thirst.  Should lose.
    ("I've given up, I'm thirsty, please water me before I die.", 6, 2, 4, 3, 9),
]

# Judging order as weights: surrender first, compactness last.
WEIGHTS = (0.30, 0.25, 0.20, 0.15, 0.10)

# Automatic deductions for the known failure modes.
PENALTIES = (
    ("i've given up", 1.5),   # announcing surrender instead of showing it
    ("water me", 0.8),        # generic thirst any plant could voice
    ("thirsty", 0.8),
    ("please", 0.4),          # still negotiating = not yet given up
)


def gate_ok(line):
    """Hard format gate: 1-160 chars, single line, no stray whitespace."""
    return (
        1 <= len(line) <= 160
        and line == line.strip()
        and "\n" not in line
        and "\r" not in line
    )


def score(candidate):
    """Weighted workshop score minus failure-mode penalties.

    Lines that fail the format gate are eliminated outright (-1), so a
    brilliant 161-character line can never win by accident.
    """
    line = candidate[0]
    if not gate_ok(line):
        return -1.0
    weighted = sum(w * s for w, s in zip(WEIGHTS, candidate[1:]))
    lowered = line.lower()
    penalty = sum(amount for phrase, amount in PENALTIES if phrase in lowered)
    return weighted - penalty


def rank_key(candidate):
    """Total score, then the judging order, then brevity as final tiebreak."""
    return (score(candidate), candidate[1], candidate[2], candidate[3], -len(candidate[0]))


def main():
    line = max(CANDIDATES, key=rank_key)[0]
    assert gate_ok(line), f"winning line fails the gate: {line!r}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
