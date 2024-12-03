from itertools import pairwise, combinations

with open("input.txt") as f:
    lines = f.readlines()

levels = [list(map(int, l.split())) for l in lines]

num_safe = 0
bad_levels = []
for l in levels:
    diffs = []
    for p in pairwise(l):
        diffs.append(p[0] - p[1])
    if all([i > 0 for i in diffs]) or all(i < 0 for i in diffs):
        if all([abs(i) >= 1 and abs(i)<=3 for i in diffs]):
            num_safe += 1
            continue
    bad_levels.append(l)
    
for b in bad_levels:
    good = False
    for b2 in combinations(b, len(b) - 1):
        diffs = []
        for p in pairwise(b2):
            diffs.append(p[0] - p[1])
        if all([i > 0 for i in diffs]) or all(i < 0 for i in diffs):
            if all([abs(i) >= 1 and abs(i)<=3 for i in diffs]):
                good = True
        if good:
            num_safe += 1
            break

print(num_safe)
