n = int(input())
f = 1
s = 0
z = n
for i in range(len(str(n))):
    x = n % 10 
    n = int(n/10)
    for j in range(1, x+1):
        f *= j
    print(f)
    s += f
    f = 1

if z == s:
    print(s," is a strong number")
else:
    print(s,"is not a strong number")