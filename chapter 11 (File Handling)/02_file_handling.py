# What is CSV?

# CSV(Comma Separated Values) is a file format used to store tabular data in plain text. 

# Simple Understanding

# Looks like a table (Excel-like)

# name,age,city
# Sayan,22,Kolkata
# Disha,21,Delhi


# Where CSV is used?
# Excel files
# Data analysis
# Backend systems
# APIs / data exchange


# Step 1: Import CSV module
# import csv 

# Reading CSV
# Example CSV (data.csv)

# name,age
# Sayan,22
# Disha,21


# Read using csv.reader 
import csv

with open("data.csv", "r") as file:
    reader = csv.reader(file)   # This converts text → structured rows

    for row in reader:
        print(row)

# Output
# ['name', 'age']
# ['Sayan', '22']
# ['Disha', '21']


# Importnt: each row is a list 

# Why csv.reader(file)?
# Problem
# When you open a CSV file normally:

with open("data.csv", "r") as file:
    data = file.read()
    print(data)

# Output:
# name,age
# Sayan,22
# Disha,21

# This is just plain text, not structured ❌

# Solution: csv.reader()
# reader = csv.reader(file)

# This converts text → structured rows

# What reader actually is?

# It is an iterator (like generator)
# It gives rows one by one


# Why we use loop?
# for row in reader:
#     print(row)

# Because:
# CSV has multiple rows
# reader gives one row at a time

# Each row looks like: ['Sayan', '22']

# That’s why we loop

# N.B.:- csv.reader(file) → converts CSV into rows (list format)

# Writing csv  
# Using writerow()

import csv

with open("data.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["name", "age"])
    writer.writerow(["Sayan", 22])
    writer.writerow(["Disha", 21])

# Important: newline="" → prevents blank lines (Windows issue)


# Writing Multiple rows 
rows = [
    ["names", "age"],
    ["Sayan", 22],
    ["Disha", 21]
]

with open("data.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerows(rows)


# Difference
# Method	            Use
# writerow()	       one row
# writerows()	    multiple rows


# Why csv.writer(file)?
# writer = csv.writer(file)

# This creates a writer object
# Used to write data in proper CSV format

# Why writer.writerow([...])?
# writer.writerow(["Sayan", 22])

# Because:
# CSV stores data in columns
# Each row = list

# Why list?
# ["Sayan", 22]

# Means:
# column1 = Sayan
# column2 = 22

# Output in file:
# Sayan,22

# Why writerows()?
# writer.writerows([
#     ["Sayan", 22],
#     ["Disha", 21]
# ])

# Used to write multiple rows at once

# Why newline=""?
# with open("data.csv", "w", newline="")

# Without this:
# Extra blank lines may appear (especially in Windows)

# So:
# Always use newline="" while writing CSV

# Dictionary csv 
# Writing using Dict

import csv

with open("data.csv", "w", newline="") as file:
    fieldnames = ["name", "age"]    # These are column names

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()    # write header row
    writer.writerow({"name": "Sayan", "age": 22})
    writer.writerow({"name": "Disha", "age": 21})


# Reading using Dict 
import csv

with open("data.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row)

# Output
# {'name': 'Sayan', 'age': '22'}
# {'name': 'Disha', 'age': '21'}


# Why DictReader is better?

# Instead of index:
# row[0] ❌

# You can use:
# row["name"] ✅


# One-line memory 
# CSv = table data stored as text 


# DictReader & DictWriter (VERY IMPORTANT)
# Problem with normal reader

# ['Sayan', '22']
# Access like:
# row[0], row[1]

# ❌ Not readable
# ❌ Not clear

# Solution: Dictionary

# DictReader
# reader = csv.DictReader(file)

# Output: {'name': 'Sayan', 'age': '22'}

# How it works?
# CSV file:

# name,age
# Sayan,22

# First row = header
# So:
# name → key
# age → key

# Why better?
# row["name"]   # clear ✅
# row[0]        # confusing ❌

# DictWriter
# What is fieldnames?
# fieldnames = ["name", "age"]
# These are column names (headers)

# Why needed?
# To tell Python:

# which columns exist
# and their order

# Example
# writer = csv.DictWriter(file, fieldnames=fieldnames)

# Why writeheader()?
# writer.writeheader()

# Writes:
# name,age
# Without this → no header ❌

# Writing data
# writer.writerow({"name": "Sayan", "age": 22})

# Output: Sayan,22

# Full Flow (DictWriter)
# fieldnames → column names  
# writeheader() → write header row  
# writerow() → write data row  


# Final Understanding
# Normal CSV: ['Sayan', '22']
# use index 

# Dict CSV: {'name': 'Sayan', 'age': '22'}
# use keys(better)

# When to use what?
# Type	            Use
# reader	        simple cases
# DictReader	    real projects




# why newline="" is required while we write files or append files in csv?

# with open("data.csv", "w", newline="") as file:
# newline="" controls how Python handles line breaks (\n)

# The Actual Problem
# CSV writer already adds a new line automatically.
# But when Python opens a file normally on Windows:
# Python ALSO tries to add line breaks


# So both:

# Python
# CSV module
# add new lines together ❌

# Result Without newline=""
# You may get:

# Name,Age

# Sayan,22

# Disha,21


# Extra blank lines appear ❌


# Solution: newline=""

# tells Python:
# “Do NOT handle line breaks yourself.
# Let the csv module manage them.”

# Simple Understanding
# Without newline:
# Python adds newline
# +
# CSV adds newline
# =
# double newline ❌

# With: newline=""
# only CSV handles newlines ✔

# newline="" is used while writing CSV files to prevent extra blank lines caused by automatic newline handling by Python and the CSV module together.


# Some Important concepts about the dictionary csv 

# Why use DictWriter?
# Normally with writerow():
# writer.writerow(["Sayan", 22])

# You must remember:
# index 0 → name
# index 1 → age

# ❌ Can become confusing in large data.

# DictWriter Solution
# Instead of lists:
# {"name": "Sayan", "age": 22}

# Now data becomes:
# key → column name
# value → actual data


# ✔ More readable
# ✔ More professional
# ✔ Easier to manage


# Why fieldnames?
# fieldnames = ["name", "age"]

# This tells Python:
# What are the column names?
# What order should columns appear?

# Why important?
# Suppose dictionary is:
# {"age": 22, "name": "Sayan"}

# Without fieldnames:
# Python may not know proper order clearly.


# So fieldnames fixes structure
# ["name", "age"]

# means:
# 1st column → name
# 2nd column → age

# Why this line?
# writer = csv.DictWriter(file, fieldnames=fieldnames)

# This has TWO parts:

# file
# Which file to write into

# fieldnames=fieldnames
# This means: parameter name = variable value

# Understand clearly
# Inside DictWriter, there is a parameter named: fieldnames

# And YOU created variable:
# fieldnames = ["name", "age"]

# So: fieldnames=fieldnames

# means: Use my fieldnames variable as the fieldnames argument


# Why writeheader()?
# writer.writeheader()
# Writes: name,age
# to CSV file.

# Without writeheader()

# File becomes:

# Sayan,22
# Disha,21

# ❌ No column names.


# Then this part
# writer.writerow({"name": "Sayan", "age": 22})

#  DictWriter sees:

# name → column
# age → column

# and writes:
# Sayan,22

# according to fieldnames order.


# Complete Flow
# Step 1
# fieldnames = ["name", "age"]
# Define columns


# Step 2
# writer = csv.DictWriter(...)
# Create dictionary-based writer


# Step 3
# writer.writeheader()
# Write column names


# Step 4
# writer.writerow({...})
# Write row data


# Final Understanding
# Thing	                Purpose
# DictWriter	        write dictionary data
# fieldnames	        define column names/order
# writeheader()	        write header row
# writerow()	        write one data row