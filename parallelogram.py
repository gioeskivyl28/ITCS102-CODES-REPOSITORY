rows = int(input("Enter the number of rows: "))

for i in range(rows):
    print(" " * (rows - i - 1), end="")
    for j in range(rows):
        if i == 0 or i == rows - 1 or j == 0 or j == rows - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
