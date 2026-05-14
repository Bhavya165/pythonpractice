try:
    library = input()
    if library not in ["numpy","pandas","tkinter","matplotlib","random"]:
        raise ValueError("Library not supported")
    else:
        print("Library Loaded Successfullyy")
except ValueError as e:
    print(e)