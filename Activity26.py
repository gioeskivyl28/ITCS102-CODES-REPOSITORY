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
        loop()
    elif tanong  == "2":
        student()
    elif tanong == "3":
        fibonacci()
    elif tanong == "4":
        square()
    elif tanong == "5":
        print("Exiting program...")
        break
    else:
        print("Invalid option. Please select 1-5.")
