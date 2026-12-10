from aoc import get_input
lines = "obbvb"
waypoint = "roygbv"
lines = get_input(2)

dist = 0
for c in lines:
    if c == waypoint[0]:
        dist += 6
    else: 
        index = waypoint.index(c) 
        dist += index
        waypoint = waypoint[index:] + waypoint[0:index]
print(dist)

# part 2
lines = "groovyyoyo"
lines = get_input(2)
from collections import Counter
waypoint = "roygbv"
counter = Counter(lines)
n = waypoint[0]
dist = 0
seen = set()
while len(seen) != len(set(lines)):
    dist += counter[n] * 6
    seen.add(n)
    index = waypoint.index(n)
    temp_waypoint = (waypoint[index:] + waypoint[0:index])[::-1]
    for idx in range(len(temp_waypoint)):
       c = temp_waypoint[idx]
       if c in lines and c not in seen:
           dist += 5 - temp_waypoint.index(c)
           counter[c] -= 1
           n = c
           break
print(dist)

