lines = """162,817,812
57,618,57
906,360,560
592,479,940
352,342,300
466,668,158
542,29,236
431,825,988
739,650,466
52,470,668
216,146,977
819,987,18
117,168,530
805,96,715
346,949,466
970,615,88
941,993,340
862,61,35
984,92,344
425,690,689"""
circuit_nums = 3

from aoc import get_input
lines = get_input(8)
circuit_nums = 1000

boxes = []
for line in lines.split('\n'):
    boxes .append(tuple(map(int, line.split(','))))

from math import sqrt
def dist(box1, box2):
    return sqrt(
            (box1[0] - box2[0]) ** 2 
            + (box1[1] - box2[1]) ** 2 
            + (box1[2] - box2[2]) ** 2)
dists = []
n = len(boxes)
for i in range(n):
    for j in range(i + 1, n):
        dists.append((dist(boxes[i], boxes[j]), i, j))
dists.sort()
part1 = dists[:circuit_nums]
seen = set()

from collections import defaultdict
graph = defaultdict(list)
while part1: 
    x, i, j = part1.pop(0)
    graph[i].append(j)
    graph[j].append(i)
    seen.add(i)
    seen.add(j)


seen = set()
circuits = []
for i in range(n):
    if i not in seen:
        circuit = 0
        stack = [i]
        while stack:
            node = stack.pop()
            if node not in seen:
                seen.add(node)
                circuit += 1
                stack.extend(graph[node])
        circuits.append(circuit) 
circuits.sort(reverse=True)
from functools import reduce
print(reduce(lambda x, y: x * y, circuits[:3], 1))

print('part 2')
graph = defaultdict(list)
while dists:
    x, i, j = dists.pop(0)
    graph[i].append(j)
    graph[j].append(i)

    stack = [i]
    seen = set()
    circuit = 0
    while stack:
        node = stack.pop()
        if node not in seen:
            seen.add(node)
            circuit += 1
            stack.extend(graph[node])
    if circuit == n:
        print(boxes[i][0] * boxes[j][0])
        break




