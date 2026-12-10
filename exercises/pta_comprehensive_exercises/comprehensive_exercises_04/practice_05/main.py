x = float(input())

if x >= 0 and x < 5:
    y = -x + 2.5
elif x >= 5 and x < 10:
    y = 2 - 1.5 * (x - 3) * (x - 3)
elif x >= 10 and x < 20:
    y = x / 2 - 1.5

print(f"{y:.3f}")