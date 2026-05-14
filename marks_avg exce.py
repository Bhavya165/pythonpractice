try:
    file = open("marks.txt","r")
    marks = file.readlines()
    total = 0
    avg = total/len(marks)
    for i in marks:
        total += int(i.strip())
        print("Average:",avg)
        file.close()
except FileNotFoundError:
    print("File not found")
except ZeroDivisionError:
    print("File empty")
