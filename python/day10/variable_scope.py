# Scope : Scope defines where a variable can be accessed in a program.

# A. Local Variable : A variable created inside a function is generally local to that function.

# B. Global variable: A variable defined at the module level can be accessed inside functions.

count = 10

def update_count():
    global count
    count = 20
    print(count)

update_count()

print(count)