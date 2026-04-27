x = (list(map(int, input().split())))
y = []

for n in x:
    if n not in y:
        y.append(n)
        
print(y)
