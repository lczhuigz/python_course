n = int(input())

students = []

for _ in range(n):
    parts = input().split()
    name = parts[0]
    ds, db, c = map(int, parts[1:4])
    students.append((name, ds, db, c))

students = sorted(students, key = lambda x:x[1] + x[2] + x[3], reverse = True)

for name, ds, db, c in students:
    print(name, ds, db, c)