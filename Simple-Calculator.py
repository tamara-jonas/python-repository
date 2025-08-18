print("Simple Calculator")

while True:
    try:
        # Get user input with error handling
        num1 = float(input("\nEnter the first number: \n"))
        operator = input("Enter an operator (+, -, *, /): \n")
        if operator not in ['+', '-', '*', '/']:
            print("Error: Invalid operator!!! Please use +, -, *, or /!!! \n")
            continue
            
        num2 = float(input("Enter the second number: \n"))
        if operator == '/' and num2 == 0:
            print("Error: Division by zero is not allowed!!! \n")
            continue

        # Perform calculation
        result = {
            "+": num1 + num2,
            "-": num1 - num2,
            "*": num1 * num2,
            "/": num1 / num2
        }[operator]

        print("Result:", result)

    except ValueError:
        print("Error: Please enter valid numbers!!! \n")
        continue

    # Ask if user wants to continue
    another_calculation = input("\nDo you want to perform another calculation? (yes/no): \n").lower()
    if another_calculation not in ('yes', 'y'):
        break

print("\nThank you for using the calculator!")