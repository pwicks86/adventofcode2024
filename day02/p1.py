from itertools import pairwise

with open("input.txt") as f:
    lines = f.readlines()

levels = [list(map(int, l.split())) for l in lines]

num_safe = 0
for l in levels:
    diffs = []
    for p in pairwise(l):
        diffs.append(p[0] - p[1])
    if all([i > 0 for i in diffs]) or all(i < 0 for i in diffs):
        if all([abs(i) >= 1 and abs(i)<=3 for i in diffs]):
            num_safe += 1
print(num_safe)
