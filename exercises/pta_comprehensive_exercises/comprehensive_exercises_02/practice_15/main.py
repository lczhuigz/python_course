source = input().strip()

if len(source) == 18 and source[:17].isdigit() and (source[17].isdigit() or source[17] == 'X'):
    print("Valid")
else:
    print("Invalid")