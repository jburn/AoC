with open("input.txt", "r", encoding="utf-8") as f:
    data = f.read()

ORDER = "roygbv"
META = "rvbgyo"

def distance(a, b, string):
    d = (string.index(b) - string.index(a)) % len(string)
    if d == 0:
        return 6
    return d

program = data

total = 0

curr = "r"

for i, char in enumerate(META):
    c = program.count(char)
    dist = distance(curr, char, ORDER)
    if c > 0:
        total += dist
        curr = char
    if c > 1:
        total += 6*(c-1)

print(total)