with open("input.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

with open("input.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

ints = {}
for i in lines:
    curr = int(i.strip())
    if curr not in ints:
        ints[curr] = 0
        continue
    ints[curr] += 1

ans = sorted(ints.items(), key=lambda x: x[1])
print(ans[0][0] * ans[1][0] * ans[2][0])
