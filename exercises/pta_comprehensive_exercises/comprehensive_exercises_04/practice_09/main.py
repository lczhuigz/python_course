s = input().strip()
year, month, day = map(int, s.split('-'))

def is_leap(y) -> bool:
    if y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):
        return True
    else:
        return False

days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
if is_leap(year):
    days[1] = 29

ret = sum(days[:month - 1]) + day

print(ret)