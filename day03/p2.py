
import re
with open("input.txt") as f:
    instr = f.read()

matches = list(re.finditer(r"(do\(\))|(don't\(\))|(mul\((\d{1,3}),(\d{1,3})\))", instr))
total = 0
enabled = True
for m in matches:
    if m.group(0).startswith("do("):
        enabled = True
        continue
    if m.group(0).startswith("don"):
        enabled = False
    if not enabled:
        continue
    total += int(m.group(4)) * int(m.group(5))

print(total)