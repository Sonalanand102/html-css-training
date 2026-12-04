# try : The try block contains code that might raise an exception.
# except: The except block contains the code that should execute if a matching exception occurs.

# Basic Syntax

# try:
    # Code that may raise an exception

# except:
    # Code that handles the exception


# try:
#     num1 = 10
#     num2 = 0
#     result = num1 / num2
#     print("Result:", result)
# except ZeroDivisionError:
#         print("You cannot divide by zero")

# try:

#     age = int(input("Enter your age: "))

#     print("Your age is:", age)

# except ValueError:

#     print("Please enter a valid number")

# try:

#     num1 = int(input("Enter first number: "))
#     num2 = int(input("Enter second number: "))

#     result = num1 / num2

#     print("Result:", result)

# except ZeroDivisionError:

#     print("Cannot divide by zero")

# except ValueError:

#     print("Please enter valid numbers")


# try:

#     num1 = int(input("Enter first number: "))
#     num2 = int(input("Enter second number: "))

#     print(num1 / num2)

# except (ValueError, ZeroDivisionError):

#     print("Invalid input or division by zero")

# Use this when the same handling logic is appropriate for both exceptions.

# ===============

# Accessing the exception message
# Use as to capture the exception object.

# try:

#     result = 10 / 0

# except ZeroDivisionError as error:

#     print("Error occurred:", error)

# A bare except can hide unexpected programming errors, including exceptions the programmer didn't intend to handle.

# else: The else block executes only when the try block completes without raising an exception.

# try:

#     num1 = int(input("Enter first number: "))
#     num2 = int(input("Enter second number: "))

#     result = num1 / num2

# except ValueError:

#     print("Please enter numbers only")

# except ZeroDivisionError:

#     print("Cannot divide by zero")

# else:

#     print("Division successful!")
#     print("Result:", result)


# finally : Regardless of whether an exception occurs or not, the finally block will always execute. It is typically used for cleanup actions, such as closing files or releasing resources.

# try:

#     result = 10 / 0

#     print("Result:", result)

# except ZeroDivisionError as error:

#     print("Error: ", error)

# finally:

#     print("Program execution completed")

# =========================================

file = None

try:

    file =  open("example.txt", "r")
    print("File: ",file)

    content = file.read()

    print(content)

except FileNotFoundError:

    print("File does not exist")

finally:

    if file is not None:
        file.close()
        print("Cleanup completed")

    