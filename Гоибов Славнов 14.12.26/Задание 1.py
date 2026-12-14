razmer_doski = 8

for i in range(razmer_doski):
    for j in range(razmer_doski):
        if (i + j) % 2 == 0:
            print("W", end=" ")
        else:
            print("B", end=" ")

    print()