a, b = map(int, input().split())

if b < 2:
    print('0')
else:
    is_prime = [True] * (b + 1)
    is_prime[0] = is_prime[1] = False

    for i in range(2, int(b ** 0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, b + 1, i):
                is_prime[j] = False

ans = 0

for x in range(max(a, 2), b + 1):
    if is_prime[x]:
        ans += x

print(ans)