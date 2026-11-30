def loop(numbers):
    for i in range(numbers, -1, -1):
        for _ in range(i + 1):
            print("*", end=" ")
        print()

loop(12)
loop(5)
loop(3)

def student(name, age, gender, course):
    print(f"This is {name}, {gender}, {age} years old from the {course} department. ")


student("Gio", 18, "male", "BSIT")
student("Lara", 19, "female", "BSIT")
student("Vince", 18, "male", "BSIT")
student("Maezzy", 18, "female", "BSIT")

def fibonacci(count):
    sequence = []
    a, b = 0, 1
    for _ in range(count):
        sequence.append(a)      
        a, b = b, a + b      
    return sequence

print(fibonacci(10))
print(fibonacci(5))
print(fibonacci(3))

def square(n):
    return n * n

print(square(5))
print(square(10))
print(square(15))


