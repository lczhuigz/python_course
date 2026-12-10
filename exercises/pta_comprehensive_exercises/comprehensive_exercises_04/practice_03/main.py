jishu_sum = 0
oushu_sum = 0
total = 0

for _ in range(10):
    num = int(input())
    total += num
    if num % 2 == 0:
        oushu_sum += num
    else:
        jishu_sum += num

print(f"所有奇数之和：{jishu_sum}，所有偶数之和：{oushu_sum}，平均值:{total / 10:.1f}")