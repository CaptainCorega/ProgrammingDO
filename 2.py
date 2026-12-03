n = int(input("Введи число для вычисления факториала: "))
f = 1

for i in range(2, n + 1):
    f *= i
print(f)