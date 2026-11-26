try:
    string = input().strip()
    nums = int(string)

    if nums < 2:
        print("False")
    else:
        is_prime = True
        i = 2
        while i * i <= nums:
            if nums % i == 0:
                is_prime = False
                break
            i += 1
        print("True" if is_prime else "False")
except ValueError:
    print("enter the error message")