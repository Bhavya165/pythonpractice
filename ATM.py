import time

CORRECT_PIN = "1234"
MAX_ATTEMPTS = 3
blocked = True

for attempt in range(1, MAX_ATTEMPTS + 1):
    pin = input("Enter your PIN: ")

    if pin == CORRECT_PIN:
        print("PIN accepted. Welcome!")
        blocked = False
        break
    else:
        remaining = MAX_ATTEMPTS - attempt
        print(f"Wrong PIN. You have {remaining} attempts left.")
 
        if remaining == 1:
            print("Caution: Last attempt! Card will be blocked on failure.")

if blocked:
    print("Maximum attempts reached. Your card is now blocked.")
    time.sleep(60)
    print("Lockout over. Please visit your nearest branch.")