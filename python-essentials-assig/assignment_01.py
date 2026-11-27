try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    print("Addition:", a+b)
    print("Subtraction:", a-b)
    print("Multiplication:", a*b)
    print("Division:", a/b)

    ch = input("Advanced operations? yes/no: ")

    if ch == "yes":
        print("Modulus:", a%b)
        print("Power:", a**b)

except ValueError:
    print("Invalid input")

except ZeroDivisionError:
    print("Cannot divide by zero")
