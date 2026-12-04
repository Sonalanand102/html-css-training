age = -5

# try:

#     if age < 0:
#         raise ValueError("Age cannot be negative")
    
# except ValueError as e:
#     print("Error:", e)



# def validate_age(age):

#     if age < 18:

#         raise ValueError("You must be at least 18")

#     return "Eligible"


# try:

#     result = validate_age(18)

#     print(result)

# except ValueError as error:

#     print("Validation failed:", error)

# Re-raising an exception

# Sometimes we want to catch an exception temporarily, perform some action, and then allow the exception to continue propagating.

try:

    result = 10 / 0

except ZeroDivisionError:

    # operation
    print("Cannot divide by zero. Please check your input.")

    raise

# raise without an exception object re-raises the currently handled exception.
# Note:  This is useful when you want to log an error but don't want to hide it.


    