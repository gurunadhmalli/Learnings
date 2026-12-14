def find_min(arr):
    b = arr[0]
    size = len(arr)
    for i in range(1,size):
        if arr[i]<b:
            b = arr[i]
    return b

arr = [5, 2, 9, 1, 5, 6]
result = find_min(arr)
print(result)