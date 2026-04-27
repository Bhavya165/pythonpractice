#Prime numbers in a given range
x = int(input())
y = int(input())

for n in range(x, y + 1):
    if n > 1:
        prime = True
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                prime = False
            
if prime:
    print(n)