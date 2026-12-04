def list_statistics(numbers):
    min = numbers[0]
    max = numbers[0]
    average = 0
    count = 5
    newDic = {}

    for valor in numbers:

        if max < valor: max = valor
        if min > valor: min = valor

        average+= round((valor) / count)

    newDic= {'min': min, 'max': max, 'average': average, 'count': count}
    return newDic

print(list_statistics([4, 8, 2, 10, 6]))