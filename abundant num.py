n = int(input())
div = 0
for i in range(1, n+1):
    if n % i == 0:
       div += i
if div > n:
    print(n,"is a abundant number")
else:
    print(n,"is not a abundant number") 