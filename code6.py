#Calculate sum of the elements of the array
def sum(arr):
    total = 0
    for num in arr:
        total += num
    return total

arr = [1,2,3,4,5,6,7,8]
print(sum(arr))