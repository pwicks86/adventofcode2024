from collections import defaultdict
with open("input.txt") as f:
    a = f.read()

rules, pages = a.split("\n\n")
rules = rules.splitlines()
rules = [l.split("|") for l in rules]
rules_dict = defaultdict(set)
for r in rules:
    rules_dict[int(r[0])].add(int(r[1]))

pages = [list(map(int, l.split(","))) for l in pages.splitlines()]
bad_pages = []

mid_nums = []
for page in pages:
    bad_page = False
    for idx, n in enumerate(page):
        after_rules = rules_dict.get(n, set())
        before_nums = page[:idx]
        for nn in before_nums:
            if nn in after_rules:
                bad_page = True
                break
    if not bad_page:
        try:
            mid_nums.append(page[len(page)//2])
        except:
            breakpoint()
            print("hi")

                
print(sum(mid_nums))