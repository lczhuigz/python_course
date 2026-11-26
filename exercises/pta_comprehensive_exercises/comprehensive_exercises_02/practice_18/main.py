import sys
from collections import Counter

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    a = data[1:1 + n]

    cnt = Counter(a)

    for x in a:
        if cnt[x] == 1:
            print(x)
            return

    print(-1)

if __name__ == "__main__":
    main()