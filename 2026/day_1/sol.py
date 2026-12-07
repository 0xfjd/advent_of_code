ids = list(map(int, open("input", 'r').readlines()))
counts = {}
for i in ids:
    counts[i] = int(counts.get(i) or 0) + 1
counts = sorted(list(map(lambda t:(t[1], t[0]), counts.items())))
print(counts[-1][1] * counts[-2][1] * counts[-3][1],
      counts[0][1] * counts[1][1] * counts[2][1],)
