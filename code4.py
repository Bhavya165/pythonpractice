#Count frequency of each element in an array
def freq_num(arr):
    freq= {}
    
    for i in arr:
        if i in freq:
            freq[i] += 1
        else:
            freq[i] = 1
            
    return freq

arr = [1,2,6,2,4,7,1,4,3]
print(freq_num(arr))