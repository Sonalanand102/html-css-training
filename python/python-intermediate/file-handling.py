# File handling is the process of creating, reading, writing, updating and managing files through a program.

# Types of files

# 1. Text files - .txt, .csv, .json, .xml, .py etc. (Store information as readable characters.)
# 2. Binary files - .jpg, .png, .pdf, .mp3, .doc etc. (Store information as bytes, not directly readable as ordinary text.)


# Opening a file 

# syntax : file = open("filename.txt", "mode")

# mode : What operation we want to perform
# example : 

file = open("filename.txt", "r")

# Python returns a file object.
# We can use that file object to read its contents.

print("File: ", file)
