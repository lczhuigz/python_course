import sys

def is_leap(year):
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

def is_valid_date(year, month, day):
    if year <= 0:
        return False
    if month < 1 or month > 12:
        return False
    days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]  # 修正
    if is_leap(year):
        days[1] = 29
    if day < 1 or day > days[month - 1]:
        return False
    return True

def day_of_year(year, month, day):
    days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]  # 修正
    if is_leap(year):
        days[1] = 29
    return sum(days[:month - 1]) + day

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    idx = 1
    out = []
    for _ in range(n):
        # 防御性判断，避免越界导致非零返回
        if idx + 2 >= len(data):
            out.append("ErrorInput")
            break
        try:
            year = int(data[idx])
            month = int(data[idx + 1])
            day = int(data[idx + 2])
        except ValueError:
            out.append("ErrorInput")
            idx += 3
            continue
        idx += 3

        if is_valid_date(year, month, day):
            out.append(f"Totaldays = {day_of_year(year, month, day)}")
        else:
            out.append("ErrorInput")

    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    main()