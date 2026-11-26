# Note : If a Python file is executed directly, its __name__ becomes __main__.

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

print("Welcome to Calculator!")

if __name__ == "__main__":
    print("Welcome to Calculator!")

    result = add(10, 20)
    print("Addition:", result)