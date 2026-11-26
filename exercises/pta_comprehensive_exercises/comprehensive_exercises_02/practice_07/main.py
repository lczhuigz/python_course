nums = int(input())
books = []

for _ in range(nums):
    parts = input().split()
    name = parts[0]
    count = int(parts[1])
    books.append((name, count))

books.sort(key = lambda x: (-x[1], x[0]))

for name, count in books:
    print(f"{name} {count}")