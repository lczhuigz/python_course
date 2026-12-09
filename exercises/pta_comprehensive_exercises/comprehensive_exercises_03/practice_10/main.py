import sys

s = sys.stdin.readline().rstrip('\n')
chars = sys.stdin.readline().split()
a, b = chars[0], chars[1]

target = {a, b}

for i in range(len(s) - 1, -1, -1):
    if s[i] in target:
        print(i, s[i])