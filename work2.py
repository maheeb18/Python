try:
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number:"))
    result = num1 / num2
    print("The result is:", result)
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
except ValueError:
    print("Please enter valid integers.")
except:
    print("Wrong input.")
else:
    print("Division successful.")
finally:
    print("This will always execute, regardless of whether an exception occurred or not.")