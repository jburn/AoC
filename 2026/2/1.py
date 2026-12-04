with open("input.txt", "r", encoding="utf-8") as f:
    data = f.read()

ORDER = "roygbv"

program = data

curr_i = -1
curr = "r"
total = 0

for char in program:
    if curr_i >= len(program) - 1:
        break
    nxt = program[curr_i + 1]
    dist = (ORDER.index(nxt) - ORDER.index(curr)) % 6
    if dist == 0:
        dist = 6
    total += dist

    curr_i += 1
    curr = nxt

print(total)
