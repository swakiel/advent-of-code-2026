from collections import Counter
from math import prod


# --- Part 1 ---
count = Counter()

f = open("input.txt", "r")

for number in f:
    count[int(number)] += 1

top_3 = [num for num, cnt in count.most_common(3)]
print(f"Product of 3 most common IDs: {prod(top_3)}")

# --- Part 2 ---
bottom_3 = [num for num, cnt in count.most_common()[-3:]]
print(f"Product of 3 least common IDs: {prod(bottom_3)}")
