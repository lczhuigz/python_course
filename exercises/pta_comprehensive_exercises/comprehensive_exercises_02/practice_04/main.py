coffee={'意式':10,'美式':12,'拿铁':15,'摩卡':16}

n = int(input())
total = 0
results = []

for _ in range(n):
    parts = input().split()
    name = parts[0]
    count = int(parts[1])
    total += coffee[name] * count
    results.append(f"{count}杯{name}咖啡")

for line in results:
    print(line)
    
print(f"合计{total}元")