import sys

s = sys.stdin.readline().rstrip('\n')

# 统计次数，dict 保持首次出现的插入顺序
cnt = {}
for ch in s:
    cnt[ch] = cnt.get(ch, 0) + 1

# sorted 是稳定排序，次数相同时保留首次出现顺序
for ch, n in sorted(cnt.items(), key=lambda x: -x[1]):
    print(f"{ch} : {n}")