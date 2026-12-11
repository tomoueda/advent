lines = """#######
#######
#######
#######
#######
#######
#######"""

from aoc import Grid, get_input
lines = get_input(3)
from tools import V
g = Grid(lines)

s = g.find_sets('#')

max_side = g.width

t = 0
for x in s:
    for i in range(1, max_side):
        if (x + V(i, 0) in s and
            x + V(0, i) in s and
            x + V(i, i) in s):
            t += 1

# part 2
count = 0
for x in s:
    for i in range(1, max_side):
        for j in range(max_side):
            if i == 0 and j == 0:
                continue
            t = x + V(i, j) # 5, 0
            if t not in s: 
                continue
            t += V(-j, i) # -0, 5
            if t not in s: 
                continue
            t += V(-i, -j) # 0, -5
            if t not in s: 
                continue
            count += 1
print(count)


