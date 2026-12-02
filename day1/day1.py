from collections import Counter
from math import prod
from pathlib import Path

lines = Path(__file__).with_name("input.txt").read_text().split()
common = Counter(lines).most_common()

most_commons = [int(e) for e, c in common[:3]]
least_commons = [int(e) for e, c in common[-3:]]

print(f"Most Commons product: {prod(most_commons)}")
print(f"Least Commons product: {prod(least_commons)}")
