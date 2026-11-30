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
        value = int(input("Enter a value for LOOP: "))
        loop(value)
    elif tanong == "2":
        name = input("Enter a name for STUDENT: ").strip().title()
        age = input("Enter the student's age: ").strip()
        gender = input("Enter the student's gender: ").strip()
        course = input("Enter the student's course: ").strip().upper()
        student(name, age, gender, course)
    elif tanong == "3":
        value = int(input("Enter a value for FIBONACCI: "))
        fibonacci(value)
    elif tanong == "4":
        value = int(input("Enter a value for SQUARE: "))
        square(value)
    elif tanong == "5":
        print("Exiting program...")
        break
    else:
        print("Invalid option. Please select 1-5.")
