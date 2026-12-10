nums = eval(input())
sorted_list = []

for n in nums:
    if n in sorted_list:      # 已经存在就跳过
        continue
    pos = 0
    while pos < len(sorted_list) and sorted_list[pos] > n:
        pos += 1
    sorted_list.insert(pos, n)

print(f"max={sorted_list[0]}, smax={sorted_list[1]}")