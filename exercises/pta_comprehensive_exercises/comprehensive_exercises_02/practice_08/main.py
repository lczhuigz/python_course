from collections import Counter
import sys

data = sys.stdin.read().split()
n = int(data[0])
votes = data[1: 1 + n]

count = Counter(votes)
result = sorted(count.items(), key = lambda x: (-x[1], x[0]))

for name, coun in result:
    print(f"{name} {coun}")