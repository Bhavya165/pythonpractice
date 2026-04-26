#Rearrange array in increasing-decreasing order
def rearrange(arr):
    arr.sort()
    return arr

arr = [3,6,4,2,1,8,5]
print(rearrange(arr))