def withdraw(balance,amount):
    if amount > balance:
        raise Exception("Insufficient Balance")
    else:
        return balance - amount