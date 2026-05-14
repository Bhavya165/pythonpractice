from deposit import deposit
from withdraw import withdraw

try:
    balance = 5000

    amount = int(input())

    balance = withdraw(balance, amount)

    print("Remaining Balance:", balance)

except Exception as e:
    print(e)