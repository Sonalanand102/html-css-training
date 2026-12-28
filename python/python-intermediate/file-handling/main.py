# file = open("files/notes.txt", "r")

# print("File: ", file)

# content = file.read()

# print(content)

# file.close()


# ==========================

# ways to read file contents

# 1. read() - Reads the entire file content as a single string.

# file = open("files/students.txt", "r")

# content = file.read(5)

# # Note:  read(5) reads five characters, not five lines.

# print(content)

# file.close()

# 2. readline() - Reads a single line from the file.

# file = open("files/students.txt", "r")

# line1 = file.readline()
# line2 = file.readline()
# line3 = file.readline()
# # each call continues from the current file position.

# print(line1, end="")
# print(line2, end="")
# print(line3, end="")

# file.close()

# 3. readlines() - Reads all lines from the file and returns them as a list of strings.

# file = open("files/students.txt", "r")

# students = file.readlines()

# print(students)

# for student in students:
#     print(student.strip()) # strip() removes leading/trailing whitespace, including newline characters.

# file.close()

# Reading using a loop : This is particularly useful when working with larger files.

# file = open("files/notes.txt", "r")

# for line in file:
#     # print(line)
#     print(line.strip()) # strip() removes leading/trailing whitespace, including newline characters.

# file.close()

# file objects are iterable. We can iterate through them line by line without loading all lines into a list first.

# =============================================

# 1. write() - Writes a string to the file. If the file already exists, its previous content is truncated. / Write mode overwrites existing content.

# file = open("files/notes.txt", "w")

# file.write("This is a new line.\n")
# file.write("Python Programming\n")
# file.write("File Handling\n")
# file.write("Intermediate Python\n")

# # w means write mode.
# # If the file doesn't exist, Python creates it.
# # If the file already exists, its previous content is truncated. / Write mode overwrites existing content.
# # The new content is written into the file.
# # write() does not automatically insert a newline. We must add \n ourselves.

# file.close()

# 2. writelines() - Writes a list of strings to the file. Each string in the list is written as a separate line. If the file already exists, its previous content is truncated. / Write mode overwrites existing content.

# file = open("files/notes.txt", "w")

# lines = [ 
#     "Python Programming\n", 
#     "File Handling\n", 
#     "Intermediate Python\n"
#     ]

# file.writelines(lines)

# file.close()

# =============================================

# append() - Opens the file in append mode. If the file already exists, new content is added to the end of the file without overwriting existing content. If the file doesn't exist, Python creates it.

# file = open("files/students.txt", "a")

# file.write("\nJohn Doe\n")
# file.write("Jane Smith\n")

# file.close()


# students = [
#     "Rohit\n",
#     "Karan\n",
#     "Anjali\n"
# ]

# file = open("files/students.txt", "a")

# file.writelines(students)

# file.close()


# student = input("Enter student name: ")

# file = open("files/students.txt", "a")

# file.write(f"{student}\n")

# file.close()

# file = open("files/students_2.txt", "x")

# file.write("This is a new file created using 'x' mode.\n")

# file.close()

# It creates a new file.
# If the file already exists, it raises FileExistsError.
# It prevents accidentally overwriting an existing file.

# =============================================

# 1. r+ : Read and write; file must exist
# 2. w+ : Read and write; truncates or creates
# 3. a+ : Read and append; creates if necessary

# file = open("files/notes.txt", "r+")

# content = file.read()

# print("Content:", content)

# file.write("\nLearning File Handling")

# print("Data:", file.read())

# file.close()

# r+ doesn't truncate the file.

# =================================

# file = open("files/notes.txt", "w+")

# file.write("New Python Content")

# file.seek(0)

# print(file.read())

# file.close()

# seek(0) moves the file position to the beginning.

# =============================

# file = open("files/notes.txt", "a+")

# file.write("\nNew appended content")

# file.seek(0)

# file.write("\nNew appended content2")

# print(file.read())

# file.close()

# Note :In append mode, writes go to the end even if you move the current position with seek().

# file pointers - tell() and seek()

# file pointer : Whenever we open a file, Python maintains a current position within that file. Reading and writing happen relative to that position.

# tell() : Returns the current position of the file pointer.

# file = open("files/notes.txt", "r")

# print(file.tell())

# file.read(3)

# print(file.tell())

# file.close()

# seek(offset, whence) : Moves the file pointer to a new position. The offset is the number of bytes to move, and whence determines the reference point for the offset.

# file = open("files/notes.txt", "r")

# file.read(3)

# print(file.tell()) # 3

# file.seek(0) # 0

# print(file.read()) # whole file content

# print(file.tell())

# file.close()


file = open("files/notes.txt", "r")

print(file.read(2)) # Ne

print(file.read(2)) #w_

file.seek(0) 

print(file.read(2)) #Ne

file.close()