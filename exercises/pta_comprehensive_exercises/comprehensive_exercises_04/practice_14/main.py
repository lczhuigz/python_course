import sys, re
from collections import Counter

text = sys.stdin.readline().lower()
words = [w for w in re.findall(r'[A-Za-z]+', text) if len(w) > 1]
print(max(Counter(words).values()) if words else 0)