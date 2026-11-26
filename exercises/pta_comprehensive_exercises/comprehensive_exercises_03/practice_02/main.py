import sys

odd_sum = 0
even_sum = 0
count = 0

# 读取所有输入并按空白分割
tokens = sys.stdin.read().split()

for token in tokens:
    if token == 'A':
        break
    num = int(token)
    if num % 2 != 0:   # 奇数
        odd_sum += num
    else:              # 偶数
        even_sum += num
    count += 1

avg = (odd_sum + even_sum) / count if count > 0 else 0.0
print(f"所有奇数之和：{odd_sum}，所有偶数之和：{even_sum}，平均值:{avg:.1f}")