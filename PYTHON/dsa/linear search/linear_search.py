def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1
l = [11,2,33,70,34]
result = linear_search(l, 70)
print(result)