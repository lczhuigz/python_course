import sys

def main():
    s = sys.stdin.readline().strip()

    # 1. 大小写反转
    s = ''.join(ch.lower() if ch.isupper() else ch.upper() for ch in s)

    # 2. 逆序
    s = s[::-1]

    # 3. 每个字母循环右移 3 位
    res = []
    for ch in s:
        if 'a' <= ch <= 'z':
            res.append(chr((ord(ch) - ord('a') + 3) % 26 + ord('a')))
        else:  # 'A' <= ch <= 'Z'
            res.append(chr((ord(ch) - ord('A') + 3) % 26 + ord('A')))

    print(''.join(res))

if __name__ == "__main__":
    main()