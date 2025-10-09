def calculator():
   operator = input(f"What arithmetic operation will you use? (+, -, *, /): ")

   num1 = float(input("Enter first number: "))
   num2 = float(input("Enter second number: "))

   if operator == "+":
      sum = num1 + num2
      print(f"The sum of {num1} plus {num2} is: {sum}")

   elif operator == "-":
      difference = num1 - num2
      print(f"The difference of {num1} minus {num2} is: {difference}")

   elif operator == "*":
      product = num1 * num2
      print(f"The product of {num1} times {num2} is: {product}")

   elif operator == "/":
        if num2 == 0:
            print("Error: Cannot divide by zero.")

        else:
            quotient = num1 / num2
            print(f"The quotient of {num1} divided by {num2} is: {quotient}")


calculator()