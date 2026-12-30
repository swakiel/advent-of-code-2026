from collections import Counter

pattern = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}

with open("input.txt", "r") as f:
    path = f.read().strip()


# --- Part 1 ---

distance = 0
current = "r"

for letter in path:
    move = (pattern[letter] - pattern[current]) % 6
    if move == 0:
        move = 6

    distance += move
    current = letter

print(f"Part 1: {distance}")


# --- Part 2 ---
remaining = Counter(path)

distance = 0
current = "r"

while remaining:

    # Find the colour that gives the furthest movement
    best_letter = max(
        remaining,
        key=lambda letter: (pattern[letter] - pattern[current] - 1) % 6 + 1
    )

    move = (pattern[best_letter] - pattern[current] - 1) % 6 + 1

    # First occurrence has a different distance;
    # all subsequent occurrences travel 6
    count = remaining[best_letter]
    distance += move + (count - 1) * 6

    current = best_letter
    del remaining[best_letter]

print(f"Part 2: {distance}")