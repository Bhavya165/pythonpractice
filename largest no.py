#Find the largest number in an array
def find_largest(arr):
    arr.sort()
    return arr[-1]

arr = [2, 5, 1, 3, 0]
print("largest number is:",find_largest(arr))