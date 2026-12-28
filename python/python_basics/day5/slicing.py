"""
Slicing : String slicing allows us to extract a portion of a string.

syntax : string[start:stop:step]

start: Starting index, included.
stop: Ending index, excluded.
step: How many positions to move each time.

"""
word = "PYTHON"

print(word[0:3]) #PYT
print(word[:3]) #PYT
print(word[1:]) #YTHON

# Negative slicing

word = "PYTHON"

print(word[-4:-1]) #THO

# step slicing

word = "PYTHON"

print(word[::2]) #PTO

word = "PYTHON"
# 0:P 1:Y 2:T 3:H 4:O 5:N
# P - 0-1 = -1
# N - -1-1 = -2
# 
print(word[::-1]) #NOHTYP

# When the steps are negative start iterating from back of the string.
