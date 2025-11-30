with open("input.txt") as f:
    grid = [l.strip() for l in f.readlines()]

def rot90(a):
    out_a = []
    for i in range(len(a[0])):
        new_l = []
        for l in a:
            new_l.append(l[i])
        out_a.append("".join(new_l))
    return out_a

def rot45(a):
    print(len(a))
    print(len(a[0]))
    out_a = []
    for row in range(len(a)):
        # print(row)
        row_letters = []
        for col in range(0, len(a), 1):
            # print(f"{row},{col}")
            row_letters.append(a[row][col])
            row -= 1
            if row < 0:
                break
        # print(row_letters)
        # breakpoint()
        out_a.append("".join(row_letters))
    for col in range(0, len(a)):
        row_letters = []
        row = len(a) - 1
        for cc in range(col, len(a), 1):
            row_letters.append(a[row][col])
            row -= 1
            if row < 0:
                break
        out_a.append("".join(row_letters))

    return out_a

grid45 = rot45(grid)
print(grid45)
# grid90 = rot90(grid)
# grid180 = rot90(grid90)
# grid270 = rot90(grid180)