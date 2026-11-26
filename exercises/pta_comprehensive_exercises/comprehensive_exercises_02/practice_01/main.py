date_str = input().strip()
year, month, day = map(int, date_str.split('-'))

days = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    days[2] = 29

total_days = sum(days[:month]) + day

print(total_days)