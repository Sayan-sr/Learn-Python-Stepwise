# What is File Handling?
# File handling is a process of reading from and writing to files using a program.  


# Real-Life Example
# Save user data
# Store logs
# Read configuration files
# Work with CSV (Excel-like data)


# Example Without File
# name = "Sayan"

# Data lost after program ends ❌


# Example With File
# data.txt

# Store: Sayan
# ✔ Data saved permanently


# Why File Handling is Important?
# 1. Data Persistence
# Data stays even after program stops

# 2. Real Applications
# login systems
# databases (basic level)
# reports

# 3. Data Sharing
# Files can be shared between programs


# Types of Files
# 1. Text Files
# .txt, .csv, .log

# human-readable

# 2. Binary Files
# images, videos


# Key Concept
# File handling = open → read/write → close


# Basic Flow
# file = open("file.txt", "r")   # open
# data = file.read()             # read
# file.close()                   # close


# Important Note
# File must exist for "r" mode
# Otherwise error occurs


# One-line Memory
# File handling = working with external files to store and retrieve data


# open() Function
# open() is used to open a file so that we can read or write data.


# Basic Syntax
# open("file_name", "mode")


# Example: 
# file = open("data.txt", "r")

# This means: 
# open data.txt, in read mode 


# File Modes
# 1. "r" → Read Mode

# file = open("data.txt", "r")
# ✔ Reads file
# ❌ Error if file does NOT exist


# 2. "w" → Write Mode
# file = open("data.txt", "w")

# ✔ Creates file if not exists
# ⚠️ Deletes old content (overwrite)


# 3. "a" → Append Mode
# file = open("data.txt", "a")

# ✔ Adds data at end
# ✔ Does NOT delete old data


# Visual Understanding
# r → read only 📖
# w → write (overwrite) ✍️
# a → append (add) ➕


# Example (Write Mode)
# file = open("data.txt", "w")
# file.write("Hello Sayan")
# file.close()

# File content:
# Hello Sayan


# Example (Append Mode)
# file = open("data.txt", "a")
# file.write("\nHello Disha")
# file.close()

# File content:
# Hello Sayan
# Hello Disha


# Important Rule

# Always close the file:
# file.close()

# Otherwise:
# memory issues
# file may not save properly


# One-line Memory
# open() = open a file with a specific mode to read/write data



# Mini Practice
file = open("test.txt", "w")
file.write("First")
file.close()

file = open("test.txt", "w")
file.write("Second")
file.close


# First part
# file = open("test.txt", "w")
# file.write("First")
# file.close()

# Since file doesn’t exist:

# new file created
# content = "First"

# Second part
# file = open("test.txt", "w")
# file.write("Second")
# file.close()

# "w" mode:

# clears old content ❗
# writes new content

# Final content:
# Second

# "w" mode always overwrites existing data


# A tricky Mini challenge
# What will this do?

file = open("test.txt", "a")
file.write("Hello")
file.close()

# If file already contains: Second
# What will be final content?


# If file already contains: Second

# and you run:

# file = open("test.txt", "a")
# file.write("Hello")
# file.close()

# Final content will be:
# SecondHello

# Why?
# "a" mode → append, does NOT remove old data
# No \n → no new line
# So text gets added directly


# N.B.:- Append mode adds data at the end exactly as written (including spaces/newlines)





# Reading Files
# 1. read() → Read full content

file = open("test.txt", "r")
data = file.read()
print(data)
file.close()

# Output: SecondHello


# 2. readline() → Read one line
file = open("test.txt", "r")
print(file.readline())
file.close()

# Reads only first line


# 3. readlines() → Read all lines as list
file = open("test.txt", "r")
print(file.readlines())
file.close()

# Output: ["SecondHello"]


# Important Behavior
# File pointer moves forward

# file.read()   # reads everything
# file.read()   # empty ❌


# One-line Memory
# Method	                Use
# read()	            full content
# readline()	          one line
# readlines()	        list of lines


# Practice
# suppose file contains:
# A 
# B 
# C 

# What will this print?

file = open("test.txt", "r")
print(file.readline())
print(file.readline())
file.close()

# Output
# A
# B

# Why?
# readline() reads one line at a time
# After reading a line → pointer moves to next line


# Actually, internally it reads:
# "A\n"
# "B\n"

# So if you print using print(), it looks like:
# A
# B

# Because \n creates a new line


# Key Concept: File reading works like a cursor/pointer moving forward

# One more tricky question 
file = open("test.txt", "r")
print(file.readline())
print(file.read())
file.close()

# Output
# A
# B
# C


# Step-by-Step Execution
# File content:
# A
# B
# C

# Step 1
# print(file.readline())
# Reads first line only

# Output:
# A

# Pointer now moves to line B

# Step 2
# print(file.read())

# read() reads remaining content

# So it reads:
# B
# C

# Final Output
# A
# B
# C

# read() starts from current pointer position

# Golden Rule: File methods always continue from where the pointer is

# Memory Trick
# readline() → moves pointer
# read() → reads from current position



# with open()
# with open() is used to open a file safely, and it automatically closes a file

# Old Way (Manual)
file = open("data.txt", "r")
data = file.read()
file.close()     # must remember ❗

# Problem:
# If you forget close() → issue ❌


# Modern Way (Using with)
with open("data.txt", "r") as file:
    data = file.read()
    print(data)


# How it works
# with open(...) → opens file
# as file        → gives file object
# block ends     → file closes automatically 


# Why use with open()?
# 1. No need to close manually
# 2. Cleaner code
# 3. Prevents memory/file issues
# 4. Used in real projects


# Example (Write)
with open("data.txt", "w") as file:
    file.write("Hello Sayan")

# File automatically closed ✔


# Example (Append)
with open("data.txt", "a") as file:
    file.write("\nHello Disha")

# Important Rule: Always prefer with open() over normal open()


# Scope (Important)
with open("data.txt", "r") as file:
    data = file.read()

print(file.read())      # ❌ ERROR

# File is already closed outside block


# One-line Memory: with open() = safe + automatic file handling


# Practice 
# What will this do?
with open("test.txt", "w") as file:
    file.write("Hello")

with open("test.txt", "r") as file:
    print(file.read())


# Step 1 (Write mode)

# with open("test.txt", "w") as file:
#     file.write("Hello")

# File doesn’t exist → created ✅
# Content written → "Hello"
# File automatically closed ✔


# Step 2 (Read mode)

# with open("test.txt", "r") as file:
#     print(file.read())

# File opened in read mode
# Entire content read
# Printed to console


# Final Output
# Hello

