a = int(input("Введи первое число: "))
b = int(input("Введи второе число: "))

for i in range(a, b + 1):
    if i > 1:
        is_prostoe = True
        for j in range(2, i):
            if i % j == 0:
                is_prostoe = False
                break
        if is_prostoe:
            print(i)