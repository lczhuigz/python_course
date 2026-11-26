import sys
from collections import Counter

def main():
    data = sys.stdin.read().split()
    n = int(data[0])

    out = []
    for i in range(1, n + 1):
        pwd = data[i]

        has_alpha = any(c.isalpha() for c in pwd)
        has_digit = any(c.isdigit() for c in pwd)
        has_special = ('*' in pwd) or ('#' in pwd)

        # 是否满足"同一字符出现不超过 2 次"
        max_count = max(Counter(pwd).values())
        no_repeat = (max_count <= 2)

        if has_alpha and has_digit and has_special:
            if no_repeat:
                out.append('2')   # 高
            else:
                out.append('1')   # 中
        else:
            out.append('0')       # 低

    sys.stdout.write('\n'.join(out))

if __name__ == '__main__':
    main()