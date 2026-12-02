# Simple calculator project
# Everything lives inside one function called calculator().
def calculator():
    # ---- The four math functions ----
    def add(a, b):
        return a + b

    def subtract(a, b):
        return a - b

    def multiply(a, b):
        return a * b

    def divide(a, b):
        # Guard against division by zero.
        # We return a message instead of crashing the program.
        if b == 0:
            return "Cannot divide by 0!"
        return a / b

    # ---- Main menu loop ----
    # Keeps asking the user for a choice until they choose "5".
    while True:
        print("1 Add")
        print("2 Subtract")
        print("3 Multiply")
        print("4 Divide")
        print("5 Exit")

        Choice = input("Choose the numbers: ")

        # Exit condition: breaks out of the while loop
        if Choice == "5":
            print("exit")
            break

        if Choice in ("1", "2", "3", "4"):
            # try/except: if the user types letters instead of a number,
            # float() would crash the program. Now we show a message
            # and go back to the menu instead.
            try:
                num1 = float(input("enter the first number: "))
                num2 = float(input("enter the second number: "))
            except ValueError:
                print("Please type a number, like 5 or 2.5")
                continue  # jump back to the top of the menu

            # Run the math function that matches the user's choice
            if Choice == "1":
                print("result", add(num1, num2))
            elif Choice == "2":
                print("result", subtract(num1, num2))
            elif Choice == "3":
                print("result", multiply(num1, num2))
            elif Choice == "4":
                print("result", divide(num1, num2))
        else:
            # Runs when the menu choice is not 1, 2, 3, 4 or 5
            print("please enter the number between 1 to 5")


# Start the program
calculator()