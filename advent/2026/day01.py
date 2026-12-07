lines = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

from collections import Counter
from aoc import get_input
lines = get_input(1)
c = Counter(lines.split('\n'))


sortable = []
for k, v in c.items():
    sortable.append((v, k))
sortable.sort(reverse=True)
print(int(sortable[0][1]) * int(sortable[1][1]) * int(sortable[2][1]))
print(int(sortable[-1][1]) * int(sortable[-2][1]) * int(sortable[-3][1]))
