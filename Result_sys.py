try:
    file = open("marks.txt","r")
    for i in file:
        m = int(i.strip())
        if m < 0 or m > 100:
            raise ValueError("Invalid marks")
    
        if m >= 90:
            print("Grade A")
        elif m >= 70:
            print("Grade B")
        elif m >= 50:
            print("Grade C")
        else:
            print("Fail")
    file.close()
except FileNotFoundError:
    print("File not found")
except ValueError:
    print("Invalid value")
        