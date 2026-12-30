def find_minimum_repeat(word: str): 
    n = len(word)

    for k in range(1, n+1):
        candidate = ["" for _ in range(k)]
        works = True
        for i in range(n):
            real = word[i]
            predicted = candidate[i % k]

            if real != "?":
                if predicted == "":
                    candidate[i % k] = real
                elif predicted != real:  # current pattern is no good
                    works = False
                    break

        if works:
            return k

# --- Part 1 ---

f = open("input.txt", "r")
print(sum(find_minimum_repeat(line.strip()) for line in f))


# --- Part 2 ---
f = open("input.txt", "r")
big_bar_code = "".join([line.strip() for line in f])

print(find_minimum_repeat(big_bar_code))