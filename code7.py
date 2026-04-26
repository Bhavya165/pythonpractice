#Average of all elements in an array
def Average(arr):
    total = sum(arr)
    avg = total/len(arr)
    return avg

arr = [1,7,4,9,6,8,3,4]
print(Average(arr))

arr = [2,4,46,7,8]
print(Average(arr))