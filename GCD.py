a =  int(input())
b = int(input())
gcd = 1
for i in range(1, min(a, b) + 1):
    if a % i and b % i == 0:
        gcd = i

print(gcd)