import ast

lst = ast.literal_eval(input().strip())

new_lst = lst.copy()
new_lst.sort()

print(lst)
print(new_lst)