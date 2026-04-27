#Check if a number is armstrong number of not
n = int(input())
digits = len(str(n))
if n == sum(int(d)**digits for d in str(n)):
    print(n,"is armstrong number")
else:
    print(n,"not armstrong number")