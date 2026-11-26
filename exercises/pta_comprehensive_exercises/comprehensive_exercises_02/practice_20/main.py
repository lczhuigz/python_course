import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return

    n = int(data[0])
    a = []
    idx = 1
    for _ in range(n):
        a.append(list(map(int, data[idx:idx + n])))
        idx += n

    ans = []

    def dfs(r, c, size):
        if size == 1:
            ans.append(str(a[r][c]))
            return

        half = size // 2
        # 左上
        dfs(r, c, half)
        # 右上
        dfs(r, c + half, half)
        # 左下
        dfs(r + half, c, half)
        # 右下
        dfs(r + half, c + half, half)

    dfs(0, 0, n)
    sys.stdout.write(" ".join(ans))

if __name__ == "__main__":
    main()