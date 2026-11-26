def is_leap(year):
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)


def next_day(y, m, d):
    days = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if is_leap(y):
        days[2] = 29

    d += 1
    if d > days[m]:
        d = 1
        m += 1
        if m > 12:
            m = 1
            y += 1
    return y, m, d


def main():
    n = int(input())

    y, m, d = 2022, 1, 1
    cnt = 0

    while cnt < 5 and y <= 9999:
        s = f"{y:04d}{m:02d}{d:02d}"
        if len(set(s)) == n:
            print(f"{y:04d}-{m:02d}-{d:02d}")
            cnt += 1

        y, m, d = next_day(y, m, d)


if __name__ == "__main__":
    main()