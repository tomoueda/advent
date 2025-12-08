lines = """.......S.......
...............
.......^.......
...............
......^.^......
...............
.....^.^.^.....
...............
....^.^...^....
...............
...^.^...^.^...
...............
..^...^.....^..
...............
.^.^.^.^.^...^.
..............."""

small = """.......S.......
...............
.......^.......
...............
......^.^......
..............."""

from tools import V
from collections import defaultdict, deque
from aoc import get_input
lines = get_input(7)

rows = lines.split('\n')
x = len(rows[0])
y = len(rows)

grid = defaultdict(lambda: None)

start = None

for i in range(x):
    for j in range(y):
        grid[V(i, j)] = rows[j][i]
        if grid[V(i, j)] == 'S':
            start = V(i, j)

q = deque([start])
down = V(0, 1)
seen = set()

while q:
    node = q.popleft()
    elem = node + down
    while grid[elem] == '.':
        elem += down
    if grid[elem] == '^' and elem not in seen:
        seen.add(elem)
        if elem[0] > 0:
            q.append(elem + V(-1, 0))
        if elem[0] < x - 1:
            q.append(elem + V(1, 0))
print(len(seen))


print('part 2')

q = deque([(start, start)])
from collections import defaultdict

graph = defaultdict(set)
spliter = set()

while q:
    parent, node = q.popleft()
    elem = node + down
    while grid[elem] == '.':
        elem += down
    if grid[elem] == '^':
        graph[parent].add(elem)
        if elem not in spliter:
            spliter.add(elem)
            if elem[0] > 0:
                q.append((elem, elem + V(-1, 0)))
            if elem[0] < x - 1:
                q.append((elem, elem + V(1, 0)))


memo = {}

def dp(node):
    if node not in memo:
        if node not in graph:
            memo[node] = 2
        elif len(graph[node]) == 1:
            g = list(graph[node])
            memo[node] = 1 + dp(g[0])
        elif len(graph[node]) == 2:
            g = list(graph[node])
            memo[node] = dp(g[0]) + dp(g[1])
        else:
            print(node, graph[node])
            print(node, 'i should not be here')
    return memo[node]

    
print(dp(list(graph[start])[0]))
# too small 2884334353
