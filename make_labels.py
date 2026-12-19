import csv
from collections import Counter
from pathlib import Path

ROOT = Path("phone_test")

# (first photo number, last photo number, person, scene)
SCENES = [
    (955, 1047, "A", "workshop"),
    (1048, 1062, "A", "snow"),
    (1063, 1078, "A", "workshop"),
    (1083, 1094, "A", "room"),
    (1095, 1110, "A", "lamp_table"),
    (1111, 1113, "A", "room"),
    (1114, 1215, "A", "lamp_table"),
    (1216, 1228, "A", "window"),
    (3421, 3528, "B", "cafe"),
    (3567, 3576, "B", "wood_floor"),
]
OTHER_PERSON = {1088, 1090}             # hand of a third person
HARD = {961, 972, 973, 1053}            # readable, but difficult

def describe(num):
    for first, last, person, scene in SCENES:
        if first <= num <= last:
            return ("C" if num in OTHER_PERSON else person), scene
    raise ValueError(f"photo {num} is not in SCENES")

rows = []
for p in sorted(ROOT.glob("*/*.jpg")):
    num = int(p.stem.split("_")[1])
    person, scene = describe(num)
    rows.append([p.relative_to(ROOT).as_posix(), int(p.parent.name), person, scene, int(num in HARD)])

with open(ROOT / "labels.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["filename", "label", "person", "scene", "hard"])
    w.writerows(rows)

print("rows:", len(rows))
print("per digit:", sorted(Counter(r[1] for r in rows).items()))
print("per person:", Counter(r[2] for r in rows))
print("per scene:", Counter(r[3] for r in rows))