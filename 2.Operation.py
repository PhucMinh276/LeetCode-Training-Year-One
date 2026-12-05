print("===== SIMPLE CALCULATOR =====")
try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    OP = input("Enter operation: ")
    match OP:
        case "+":
            print(num1 + num2)
        case "-":
            print(num1 - num2)
        case "*":
            print(num1 * num2)

        case "/":
            if num2 == 0:
                print("Error: Cannot divide by zero")
            else:
                print(num1 / num2)
        case _ :
            print("Invalid Operation")

except ValueError:
    print("Error: Invalid input!")

