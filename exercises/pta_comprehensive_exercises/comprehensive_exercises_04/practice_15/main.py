import sys
from collections import Counter

data = sys.stdin.read().split()
if not data:
    sys.exit()

n = int(data[0])
arr = list(map(int, data[1:1 + n]))

cnt = Counter(arr)

for x in arr:
    if cnt[x] == 1:
        print(x)
        break
else:
    print(-1)