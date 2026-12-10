try:
    n = int(input())
    ret = 20 / n
    
except ValueError:
    print("值错误，您必须输入数值")

except ZeroDivisionError:
    print("算术错误，您不能输入0")
    
else:
    print(f"20除以{n}的结果是: {ret:.2f}")
    print("没有出现异常")
