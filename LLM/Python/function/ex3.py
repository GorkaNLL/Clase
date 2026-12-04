

def multiply_list(numbers, factor):
    newArray = []
    for valor in numbers:
        newArray.append(valor * factor)
    return newArray


print(multiply_list([2, 4, 6, 8], 3))