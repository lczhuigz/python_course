nums = int(input())
a = list(map(int, input().split()))

max_left = a[0]
ans = a[0] - a[1]

for i in range(1, nums):
    ans = max(ans, max_left - a[i])
    max_left = max(max_left, a[i])

print(ans)