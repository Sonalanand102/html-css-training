# Write a Python function that accepts an integer and 
# determines whether it is even or odd.

def check_even_odd(number):

    if number%2 == 0:
        return "Even"

    return "Odd"

number = int(input("Enter your number: "))

result = check_even_odd(number)

print(number, "is", result)

