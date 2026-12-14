import csv
import sys

from router import route

# Usage: python test_router.py              (scores questions.csv)
#        python test_router.py holdout.csv  (scores another file)
filename = sys.argv[1] if len(sys.argv) > 1 else "questions.csv"

with open(filename, newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

correct = 0
by_subject = {}  # subject -> [number correct, number asked]
for row in rows:
    got = route(row["question"])
    tally = by_subject.setdefault(row["expected"], [0, 0])
    tally[1] += 1
    if got == row["expected"]:
        correct += 1
        tally[0] += 1
    else:
        print(f"Wrong: {row['question']} (expected {row['expected']}, got {got})")

for subject, (right, asked) in by_subject.items():
    print(f"{subject}: {right}/{asked}")
print(f"Score: {correct}/{len(rows)}")
