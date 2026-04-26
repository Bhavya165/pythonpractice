#Check if a number is prime or not
num = int(input("enter number: "))
 
if num < 1:
    for i in range(2,int(num**0.5) + 1):
        if num%i == 0:
            print("Not a prime number")
            break
else:
    print("it is a prime number")
    
             