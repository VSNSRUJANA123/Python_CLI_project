import math

def calculator():
    print("=== Python CLI Calculator ===")
    print("Operations: add, sub, mul, div, sin, cos, tan, log, sqrt, exit")

    while True:
        op = input("\nEnter operation: ").lower()

        if op == "exit":
            print("Exiting calculator. Goodbye!")
            break

        try:
            if op in ["add", "sub", "mul", "div"]:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                if op == "add":
                    print("Result:", a + b)
                elif op == "sub":
                    print("Result:", a - b)
                elif op == "mul":
                    print("Result:", a * b)
                elif op == "div":
                    if b != 0:
                        print("Result:", a / b)
                    else:
                        print("Error: Division by zero")

            elif op in ["sin", "cos", "tan", "log", "sqrt"]:
                x = float(input("Enter number: "))
                if op == "sin":
                    print("Result:", math.sin(math.radians(x)))
                elif op == "cos":
                    print("Result:", math.cos(math.radians(x)))
                elif op == "tan":
                    print("Result:", math.tan(math.radians(x)))
                elif op == "log":
                    print("Result:", math.log(x))
                elif op == "sqrt":
                    print("Result:", math.sqrt(x))

            else:
                print("Invalid operation!")

        except ValueError:
            print("Error: Invalid input")

calculator()
