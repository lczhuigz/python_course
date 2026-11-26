import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    q = int(data[0])
    idx = 1

    dq = deque()
    rev = False          # 逻辑顺序是否反转
    n = 0                # 数组长度
    S = 0                # 元素和
    f = 0                # 加权和

    out = []

    for _ in range(q):
        s = int(data[idx]); idx += 1

        if s == 1:
            # 循环右移：把逻辑尾部移到逻辑头部
            if not rev:
                last = dq.pop()          # 逻辑尾 = 物理尾
                dq.appendleft(last)
            else:
                last = dq.popleft()      # 逻辑尾 = 物理头
                dq.append(last)
            f = f + S - n * last

        elif s == 2:
            # 反转整个数组
            f = (n + 1) * S - f
            rev = not rev

        else:  # s == 3
            k = int(data[idx]); idx += 1
            n += 1
            S += k
            f += n * k
            if not rev:
                dq.append(k)             # 逻辑尾 = 物理尾
            else:
                dq.appendleft(k)         # 逻辑尾 = 物理头

        out.append(str(f))

    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    main()