def push(num, button):
    return num * 10 + int(button)

def multiply(num, button):
    return num * int(button[-1])

def divide(num, button):
    return num // int(button[-1])

def replace(num, button):
    num = str(num)
    return int(num.replace(button[0], button[-1]))

def octal(num):
    return int(oct(num)[2:])

def bksp(num):
    return num // 10


# --- Part 1 ---

from itertools import permutations

f = open("input.txt", "r")
buttons = [button.replace('[', '').replace(']', '') for button in f.readline().strip().split()]
buttons = buttons + buttons + buttons

output = set()

for i in range(0, 4):
    perms = permutations(buttons, i)
    for perm in perms:
        num = 0
        for button in perm:
            if len(button) == 1:
                num = push(num, button)
            elif '*' in button:
                num = multiply(num, button)
            elif '/' in button:
                num = divide(num, button)
            elif '->' in button:
                num = replace(num, button)
            elif button == 'oct':
                num = octal(num)
            elif button == 'bksp':
                num = bksp(num)

        output.add(num)

print(sum(output))


from collections import deque

reachable = {0}
queue = deque([0])

while queue:
    num = queue.popleft()

    for button in buttons:

        # Apply button
        if len(button) == 1:
            new_num = push(num, button)
        elif '*' in button:
            new_num = multiply(num, button)
        elif '/' in button:
            new_num = divide(num, button)
        elif '->' in button:
            new_num = replace(num, button)
        elif button == 'oct':
            new_num = octal(num)
        elif button == 'bksp':
            new_num = bksp(num)

        # Check microwave display limit
        if new_num <= 9999 and new_num not in reachable:
            reachable.add(new_num)
            queue.append(new_num)

print(f"Part 2: {sum(reachable)}")
print(f"Distinct reachable numbers: {len(reachable)}")