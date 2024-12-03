from collections import Counter

a_list = []
b_list = []
with open("input.txt") as f:
    lines = f.readlines()

for line in lines:
    a, b = line.strip().split()
    a_list.append(int(a))
    b_list.append(int(b))

a_list.sort()
b_list.sort()
b_count = Counter(b_list)

score = 0
for el in a_list:
    if el in b_list:
        score += (el * b_count[el])
print(score)
