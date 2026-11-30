from Acrivity25 import loop
from Acrivity25 import student
from Acrivity25 import fibonacci
from Acrivity25 import square

while True:
    print("MINI MENU")
    print("SELECT AN OPTION")
    print("1 - LOOP")
    print("2 - STUDENT")
    print("3 - FIBONACCI")
    print("4 - SQUARE")
    print("5 - EXIT")
    print("")

    tanong = input("Enter an option (1-5): ")

    if tanong == "1":
        value = input("Enter a value for LOOP: ")
        loop(value)
    elif tanong  == "2":
        value = input("Enter a value for STUDENT: ")
        student(value)
    elif tanong == "3":
        value = input("Enter a value for FIBONACCI: ")
        fibonacci(value)
    elif tanong == "4":
        value = input("Enter a value for SQUARE: ")
        square(value)
    elif tanong == "5":
        print("Exiting program...")
        break
    else:
        print("Invalid option. Please select 1-5.")
