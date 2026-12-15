import math

a = float(input())
b = float(input())
c = float(input())

if a + b > c and a + c > b and b + c > a:
    perimeter = a + b + c
    p = perimeter / 2
    area = math.sqrt(p * (p - a)*(p - b)*(p - c))
    print(f"三角形的周长为{perimeter:.1f}")
    print(f"三角形的面积为{area:.1f}")
else:
    print("输入的三边无法构成三角形")