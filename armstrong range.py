#armstrong numbers in a given range
a = int(input())
b = int(input())
for n in range(a, b+1):
    digits = len(str(n))
    if n == sum(int(d)**digits for d in str(n)):
        print(n)