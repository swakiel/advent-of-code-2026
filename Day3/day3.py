# --- Part 1 ---
f = open("input.txt", "r")
grid = [line.strip() for line in f]

height = len(grid)

trees = {
    (r, c)
    for r, line in enumerate(grid)
    for c, sign in enumerate(line)
    if sign == "#"
}

squares = 0
for r, c in trees:
    for i in range(1, height - r + 1): 
        # checking each corner exists
        if (r + i, c) in trees and (r, c + i) in trees and (r + i, c + i) in trees:
            squares += 1
print(squares)


# --- Part 2 ---
for r, c in trees:
    for i in range(1, height - r + 1): 
        for j in range(1, c+1):
            # checking each corner exists
            if (r + i, c - j) in trees and (r + j, c + i) in trees and (r + i + j, c + i - j) in trees:
                squares += 1

print(squares)