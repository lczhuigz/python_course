score = int(input().strip())
match(score // 10):
    case 9 | 10:
        grade = "优"
    case 8:
        grade = "良"
    case 7:
        grade = "中"
    case 6:
        grade = "及格"
    case _:
        grade = "不及格"

print(f"对应的等级为{grade}")