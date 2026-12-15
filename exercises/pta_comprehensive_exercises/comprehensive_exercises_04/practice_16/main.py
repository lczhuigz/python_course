import sys

s = sys.stdin.readline().strip()

freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

print(freq)