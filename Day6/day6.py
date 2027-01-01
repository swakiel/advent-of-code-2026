# --- Part 1 ---
'''
plan: 

step 1 - enter all points in a graph
step 2 - find corners and edges and construct perimetre of square
step 3 - find midpoint edge of two opposite sides
step 4 - do BFS between these two midpoints. the middle of this path will be middle of square

'''

graph = {}
f = open("input.txt", "r")

for line in f:
    node, edges = line.strip().split("-")
    edges = edges.split(",")

    if node not in graph:
        graph[node] = []

    for edge in edges:
        if edge not in graph:
            graph[edge] = []

        graph[node].append(edge)
        graph[edge].append(node)

size = int(len(graph)**0.5)

corners = [node for node in graph if len(graph[node]) == 2]
edges = {node for node in graph if len(graph[node]) == 3}

current = corners[0]
seen = {current}
loop = [current]
updated = True

while updated:
    updated = False
    for node in graph[current]:
        if (node in edges or node in corners) and node not in seen:
            updated = True
            current = node
            seen.add(node)
            loop.append(node)
            break

mid1, mid2 = loop[size//2], loop[5 * (size//2)]

steps = 0
queue = [[mid1, [mid1]]]
seen = {mid1}
searching = True

while searching:
    next_queue = []
    steps += 1
    for node, path in queue:
        for n in graph[node]:
            if n not in seen:
                new_path = path.copy()
                new_path.append(n)
                next_queue.append([n, new_path])
                seen.add(n)

            if n == mid2:
                path.append(mid2)
                print(f"Mid point of square: {path[size//2]}")
                searching = False
                break
            
    queue = next_queue

