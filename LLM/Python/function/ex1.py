def sum_positives(array):
    valor = 0
    for i in array:
        if i > 0:
            valor += i
    return valor
print(sum_positives([3, -2, 7, 0, -5, 4]))