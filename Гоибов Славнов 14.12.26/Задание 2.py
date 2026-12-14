n = int(input("Введи натуральное число: "))

while n >= 10:
    total = 0
    for i in str(n):
        total += int(i)
    n = total
print(n)