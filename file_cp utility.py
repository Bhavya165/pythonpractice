try:
    source = open("users.txt","r")
    content = source.read()
    destination = open("marks.txt","w")
    destination.write(content)
    print("File copied sucessfully")
    
    source.close()
    destination.close()
except FileNotFoundError as e:
    print(e)
except PermissionError:
    print("Permission denied")    