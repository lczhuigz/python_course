import sys
import math

data = sys.stdin.read().split()
if not data:
    sys.exit()

T = int(data[0])
ret = []

for i in range(1, T + 1):
    c = int(data[i])
    flag = False

    for a in range(math.isqrt(c) + 1):
        rem = c - a * a
        b = math.isqrt(rem)
        if b * b == rem:
            flag = True
            break
    ret.append("YES" if flag else "NO")

print("\n".join(ret))