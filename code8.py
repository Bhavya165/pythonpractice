#Adding Element in an array
def insert_beg(arr):
    arr.insert(0, 10)
    return arr

def insert_end(arr):
    arr.append(34)
    return arr

arr = [23,14,46,32,52]
print(insert_beg(arr))
print(insert_end(arr))