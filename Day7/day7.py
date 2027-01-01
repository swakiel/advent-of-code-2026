#--- Part 1---

coords = {}
instructions = {}

f = open('input.txt', 'r')

for line in f:
    parts = line.strip().split()
    location = parts[0]

    # if location in coords or location in instructions:
    #     print(location)


    if 'is at' in line:
        coords[location] = parts[-1].split(',')

    elif 'between' in line:
        instructions[location] = ['between', [parts[-1], parts[-3]]]

    else:
        instructions[location] = ['relative', [parts[-1], parts[-3].split(',')]]


def rec_find(location):
    if location in coords:
        return (int(coords[location][0]), int(coords[location][1]))

    instruction = instructions[location]
    if instruction[0] == 'between':
        x1, y1 = rec_find(instruction[1][0])
        x2, y2 = rec_find(instruction[1][1])

        coords[location] = (x1 + x2)/2, (y1 + y2)/2
        del instructions[location]

        return (x1 + x2)/2, (y1 + y2)/2

    x, y = rec_find(instruction[1][0])
    offset_x, offset_y = instruction[1][1]

    coords[location] = x + int(offset_x), y + int(offset_y)
    del instructions[location]
    return x + int(offset_x), y + int(offset_y)

print(rec_find("SHOVEL"))
