def greater_than(numbers, threshold):
    newArray=[]
    for i in numbers:
        if i > threshold:
            newArray.append(i)
    return newArray


print(greater_than([4, 12, 7, 20, 3, 15], 10))