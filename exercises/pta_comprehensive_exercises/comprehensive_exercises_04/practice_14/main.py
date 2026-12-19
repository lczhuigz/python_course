words = input().split()
count = {}
for w in words:
    count[w] = count.get(w, 0) + 1
if count:
    print(max(count.values()))
else:
    print(0)