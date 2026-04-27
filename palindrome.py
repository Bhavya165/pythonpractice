#Check if a number is Palindrome or Not
num = int(input("Enter num: "))

if str(num) == str(num)[::-1]:
    print(num,"is a palindrome")
else:
    print(num,"is not palindrome")

