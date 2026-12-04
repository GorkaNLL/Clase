num = 11

for i in range(num):
    for j in range(num):
        borde = i == 0 or j == 0 or j == num - 1 or i == num - 1
        cruz = i == j or i + j == num - 1
        mas = i == num // 2 or j == num // 2
        if borde or cruz or mas:
            print("* ", end=" ")
        else:
            print("  ", end=" ")
    print("")
