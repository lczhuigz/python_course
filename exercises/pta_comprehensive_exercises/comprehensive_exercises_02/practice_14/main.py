import sys
import math

data = sys.stdin.read().split()
if data:

    n = int(data[0])
    idx = 1
    ans = []
    
    for _ in range(n):
        a = int(data[idx])
        b = int(data[idx + 1])
        idx += 2
    
        # 分子或分母为 0
        if a == 0 or b == 0:
            ans.append("0")
        # 能整除，输出整数
        elif a % b == 0:
            ans.append(str(a // b))
        # 否则输出最简分数
        else:
            g = math.gcd(a, b)
            ans.append(f"{a // g}/{b // g}")
    
    print("\n".join(ans))