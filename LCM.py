x = int(input())
y = int(input())
gcd = 1
for i in range(1, min(x, y) + 1):
    if x % i and y % i == 0:
        gcd = i
    LCM = (x * y)//i
    
print(LCM)