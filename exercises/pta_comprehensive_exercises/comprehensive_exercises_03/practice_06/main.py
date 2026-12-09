num = input().strip()

nums = list(map(int, num.strip('[]').split(',')))

avg = sum(abs(x) for x in nums) / len(nums)

print(f"{avg:.2f}")