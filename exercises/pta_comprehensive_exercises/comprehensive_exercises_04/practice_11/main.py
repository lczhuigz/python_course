str = "人生苦短我用Python"
n = int(input().strip())
if n <= 12:
    print(str[:n])
else:
    print("n必须小于等于12")