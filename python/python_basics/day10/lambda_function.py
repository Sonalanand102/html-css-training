# lambda_function : A lambda function is a small anonymous function written in a single expression. It is useful when we need a simple function without defining it using def.

# syntax : lambda arguments: expression

# def square(x):
#     return x * x

# square = lambda x: x * x

# print(square(5))

# add = lambda a, b: a + b

# print(add(10, 20))

is_even = lambda number: number % 2 == 0

print(is_even(10))
print(is_even(7))

