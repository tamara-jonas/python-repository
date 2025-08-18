print("Simple Calculator")

num1 = float(input("Enter the first number: \n"))
operator = input("Enter an operator: \n")
num2 = float(input("Enter the second number: \n"))

result={
    "+": num1 + num2,
    "-": num1 - num2,
    "*": num1 * num2,
    "/": num1 / num2
}.get(operator,"Invalid Operator! Select valid operator.")

print("Result: \n",result)