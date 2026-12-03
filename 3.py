m = int(input("Введи первое число:"))
n = int(input("Введи второе число:"))

if m < n:
    for i in range(m, n + 1):
        print(i)
else:
    for i in range(m, n - 1, -1):
        print(i)


