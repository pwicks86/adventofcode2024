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

diff = 0
for i in range(len(a_list)):
    a = a_list[i]
    b = b_list[i]
    diff += abs(a-b)

print(diff)
