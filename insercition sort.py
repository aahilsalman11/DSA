data = [4,12,34,1,2,19,11]
for i in range(1, len(data)):
    key = data[i]
    j = i - 1
    while j  >= 0:
        if key < data[j]:
            temp = data[j+1]
            data[j+1] = data[j]
            data[j] = temp
        j = j-1
print(data)