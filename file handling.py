try:
    file = open("users.txt", "r")

    data = file.readline().split()

    username = input()
    password = input()

    if username == data[0] and password == data[1]:
        print("Login Successful")

    else:
        print("Invalid Credentials")

    file.close()

except FileNotFoundError:
    print("File Not Found")