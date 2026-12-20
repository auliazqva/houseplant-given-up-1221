#!/usr/bin/env python3
"""One line from a houseplant that has quietly given up.

Workshops candidate lines and scores them the way the judge brief does,
most important first: (1) clearly given up, (2) specific houseplant
grievance, (3) owner feels accused, (4) deadpan/resigned, (5) compact.
Generic thirst complaints and direct confessions are scored down.
"""
import os

# (line, given_up, specific, accused, deadpan, compact)
CANDIDATES = [
    ("Water me or don't, but stop apologizing to the new plant for how I look.", 8, 8, 9, 9, 10),
    ("You talk to the new plant every morning; to me you only say 'oh no' when company comes.", 8, 9, 9, 9, 8),
    ("I dropped three leaves this week and you swept them up like I'd made a mess on purpose.", 8, 9, 8, 9, 8),
    ("Don't buy me a bigger pot; buy the new plant one and let me die in a size I know.", 10, 8, 8, 10, 9),
    ("You remembered my watering day again \u2014 it was Thursday, it's always been Thursday, please stop looking proud.", 7, 10, 10, 9, 7),
    ("Please stop rotating me toward the light \u2014 I've seen the room, there's nothing in it worth growing toward.", 10, 9, 7, 10, 8),
    ("You named the new plant, gave it the window and a watering app \u2014 I get moved for vacuuming and called 'resilient.'", 8, 10, 10, 9, 7),
    ("Don't set another reminder. You've snoozed 'water fern' since March; at this point I'm committed to the bit.", 10, 10, 10, 8, 8),
    ("I've stopped leaning toward the window. Let the new plant have the light \u2014 it'll learn what 'low-maintenance' means by March.", 10, 10, 10, 10, 8),
    ("The new plant got a name, the good window, and a watering app; I got moved behind the curtain and praised for being 'low-maintenance.'", 8, 10, 10, 9, 7),
    ("I'm not asking for the good window anymore; the new plant can have it, I'll just photosynthesize my resentment.", 10, 9, 7, 8, 8),
    ("You gave the new plant a mister; I get the leftover ice from your drink, when you remember drinks exist.", 8, 10, 9, 9, 8),
    ("Please stop telling guests I'm 'low-maintenance'; I've been holding this brown leaf since March to prove a point.", 9, 9, 10, 9, 8),
    ("I've stopped dropping leaves where you'll notice. Sweeping was the most attention I got all spring.", 10, 9, 9, 10, 9),
    ("Keep the curtain closed. I've made peace with the dust, the dark, and being the plant you warn guests about.", 10, 9, 8, 10, 8),
    ("No, don't water me now \u2014 the new plant is watching, and I don't want it getting ideas about this house.", 10, 10, 9, 10, 8),
]

WEIGHTS = (0.30, 0.25, 0.20, 0.15, 0.10)

def gate_ok(line):
    return 1 <= len(line) <= 160 and line == line.strip() and "\n" not in line and "\r" not in line

def score(c):
    if not gate_ok(c[0]):
        return -1.0
    return sum(w * s for w, s in zip(WEIGHTS, c[1:]))

def rank_key(c):
    return (score(c), c[1], c[2], c[3], -len(c[0]))

def main():
    line = max(CANDIDATES, key=rank_key)[0]
    assert gate_ok(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)

if __name__ == "__main__":
    main()
