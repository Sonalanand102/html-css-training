# Text files are opened in text mode, which is the default mode. In text mode, data is read and written as strings. This is suitable for text files like .txt, .csv, etc.
# file = open("files/notes.txt", "r")

# read() - Returns strings when reading.
# Uses a text encoding, normally UTF-8.
# Suitable for text files.

# Binary files are opened in binary mode, which is indicated by the 'b' in the mode string. In binary mode, data is read and written as bytes objects. This is suitable for non-text files like images, audio files, etc.
# file = open("files/image.png", "rb")

# file = open("files/notes.txt", "r")

# content = file.read()

# print(content)

# file.close()

# b prefix: the result is a bytes object.

# common binary modes:
# 'rb' - read binary
# 'wb' - write binary
# 'ab' - append binary
# 'xb' - create binary file, fails if file exists
# 'rb+' - read and write binary

# the drawback with open() is that if an exception interrupts execution before file.close(), the file might remain open until it is cleaned up.
# to overcome this, we can use the with statement to open files. The with statement automatically takes care of closing the file when the block is exited, even if an exception occurs.

# syntax

# with open("filename.txt", "mode") as file:

#     # Perform file operations here

# When the block exits, Python automatically closes the file, including when an exception occurs inside the block.

# with open("files/notes.txt", "r") as file:

#     content = file.read()

#     print(content)


# print(file.closed)

# common file related exceptions:
# 1. FileNotFoundError - File doesn't exist
# 2. PermissionError - Permission is insufficient
# 3.IsADirectoryError - Trying to open a directory as a normal file
# 4.UnicodeDecodeError - File bytes cannot be decoded using the selected encoding
# 5. FileExistsError - Exclusive creation attempted for an existing file
# 6. OSError - General operating-system-related file error

try:

    with open("files/notes.txt", "w", encoding="utf-8") as file:

        content = file.read()

        print(content)

except FileNotFoundError:

    print("The requested file does not exist")

except PermissionError:

    print("You don't have permission to read this file")

except OSError as error:

    print("File operation failed:", error)
 
