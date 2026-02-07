def getMaxLength(a, a_size):
    counter = 0
    MaxOnes = 0
    for i in range(0, a_size):
        if(a[i] == 0):
            counter = 0
        else:
            counter += 1
            MaxOnes = max(MaxOnes, counter)
    return MaxOnes

a = [1, 1, 0, 0, 1, 0, 1, 0, 1, 1, 1, 1]
a_size = len(a)

print("Max 1's : ", getMaxLength(a, a_size))