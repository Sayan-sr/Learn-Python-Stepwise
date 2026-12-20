# what is a package ?
# A package is a folder that contains multiple Python modules (and possibly sub-packages) used to organize code in a structured way.


# Very Simple Understanding
# Module → one .py file
# Package → folder containing multiple .py files


# Example Structure
# my_package/
# │
# ├── module1.py
# ├── module2.py

#  Here:

# module1.py = module
# module2.py = module
# my_package = package


# Real-Life Analogy
# Function → Tool 🔧  
# Module → Toolbox 🧰  
# Package → Workshop 🏭



# Why do we use packages?

#  1. Organize large projects

# Instead of one big file:

# ❌ messy_code.py

#  We use:

# project/
#    utils/
#    database/
#    api/


# 2. Code becomes readable
# Easy to find files
# Clean structure


# 3. Reusability
# Reuse modules easily
# Share code across projects


# Real Project Example
# ecommerce/
# │
# ├── users/
# │   ├── login.py
# │   ├── register.py
# │
# ├── products/
# │   ├── list.py
# │   ├── cart.py

# This is a package-based structure



# Difference: Module vs Package
# Feature	        Module	                Package
# Type	             File	                 Folder
# Contains	   Functions, classes	        Modules
# Example	        math.py	                 math/




# What is __init__.py?

#  It is a special file that:
# • tells Python → “this folder is a package”
# • can run initialization code


# Simple Definition
# __init__.py is used to mark a directory as a Python package and optionally initialize it.

# Example

# utils/
# │
# ├── __init__.py
# ├── math_utils.py
# ├── string_utils.py



# Importing from Packages

# First, Setup Example

# Let’s say your folder structure is:

# project/
# │
# ├── main.py
# │
# └── utils/
#     ├── __init__.py
#     ├── math_utils.py


# Inside math_utils.py
# def add(a, b):
#     return a + b


# Method 1: Import full module
#  main.py 
# (inside main.py we have to write like this)

# import utils.math_utils
# print(utils.math_utils.add(2, 3))


# Explanation
# utils → package
# math_utils → module
# add → function


# Method 2: Import module only
# from utils import math_utils
# print(math_utils.add(2, 3))



# Method 3: Import function directly
# from utils.math_utils import add
# print(add(2, 3))


# Method 4: Alias (clean code)
# import utils.math_utils as mu
# print(mu.add(2, 3))



# Which one should YOU use?
# Method	                                When to use
# import utils.module	                      safest
# from utils.module import func	        when using few functions
# alias	                                    for shorter names


# Common Mistakes

# ❌ Wrong path
# import math_utils

#  ❌ Error if not in same folder


# ❌ Forgetting package name

#  Always include:
# package.module


# ❌ Circular imports
# import same_file


# Important Rule
# Python searches modules based on folder structure





# Absolute vs Relative Import

# 1. Absolute Import
# Definition
# Absolute import means importing modules using the full path from the project root

# Example

# project/
# │
# ├── main.py
# │
# └── utils/
#     ├── __init__.py
#     ├── math_utils.py


# main.py

# from utils.math_utils import add
# print(add(2, 3))


# Why called “absolute”?

#  Because you are using full path:
# utils → math_utils → add



# Advantages
# • clear and readable
# • easy to understand
# • preferred in real projects ⭐




# 2. Relative Import
# Definition
# Relative import means importing modules relative to the current file location

# Example

# project/
# │
# └── utils/
#     ├── __init__.py
#     ├── math_utils.py
#     ├── helper.py


# helper.py

# from .math_utils import add     # . means same folder
# print(add(2, 3))



# Symbols Meaning
# Symbol	        Meaning
# .	            current folder
# ..	        parent folder


# Example
# from .math_utils import add     # same folder
# from ..module import something  # parent folder



# Important Rules

# ❌ Relative imports:

# do NOT work in standalone scripts
# can cause confusion


# Comparison
# Feature	        Absolute Import	            Relative Import
# Path	               Full path	              Short path
# Readability	         High	                   Medium
# Usage	              Preferred ⭐	             Limited use
# Interview	          Important	               Basic idea enough


