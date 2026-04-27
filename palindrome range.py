k = int(input())
a = []
for i in range (10,k):
    if str(i) == str(i)[::-1]:
        a.append(i)

print("palindrome",a)
