s = input().strip()

if len(s) == 18 and s[:17].isdigit() and (s[-1].isdigit() or s[-1] == 'X'):
    print("Valid")
else:
    print("Invalid")