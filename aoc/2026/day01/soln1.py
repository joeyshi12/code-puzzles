freqs = {}
with open("input.txt", "r") as f:
    for line in f:
        key = int(line)
        freqs[key] = freqs.get(key, 0) + 1

pairs = [(key, value) for key, value in freqs.items()]
pairs.sort(key=lambda pair: pair[1], reverse=True)
prod = 1
for key, _ in pairs[:3]:
    prod *= key

print(f"Product of most common 3 ids = {prod}")
