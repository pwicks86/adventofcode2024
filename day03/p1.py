import re
with open("input.txt") as f:
    instr = f.read()

matches = list(re.finditer(r"mul\((\d{1,3}),(\d{1,3})\)", instr))
total = 0
for m in matches:
    total += int(m.group(1)) * int(m.group(2))

print(total)