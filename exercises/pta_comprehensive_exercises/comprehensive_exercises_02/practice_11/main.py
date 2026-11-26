try:
    age = int(input().strip())
except:
    print("输入有误")
else:
    if age < 3:
        print("免费观看")
    elif age <= 12:
        print("你的票价是20元。")
    else:
        print("你的票价是40元。")
    