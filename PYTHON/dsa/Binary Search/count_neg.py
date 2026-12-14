grid = [[4, 3, 2, 1], [3, 2, 1, -1], [1, 1, -1, -2], [-1, -1, -2, -3]] 

def find_negatives(arr):
    count = 0
    for i in grid:
        size = len(i)
        start = 0
        end = size-1
        i.sort()
        for j in range(0,size):
            mid = (start+end)//2
            if arr[mid]<0:
                count+=1
  
        


# def find_negatives(arr):
#     count = 0
#     for i in grid:
#         for j in i:
#             if j<0:
#                 count+=1
#     if count == 0:
#         return "no negatives found"
#     return count

# result = find_negatives(grid)
# print(result)