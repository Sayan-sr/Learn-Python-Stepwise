print(__name__)


# Case 1: Run file2.py
# python file2.py

#  Output:
# file1

#  Because:
# file1 is imported
# So inside file1, __name__ = "file1"


#  Case 2: Run file1.py directly
# python file1.py

#  Output:
# __main__

#  Because:
# It is the main file
# So __name__ = "__main__"


# Final Understanding 
# Situation	            __name__ value
# Run file directly	        "__main__"
# Import file	            "file_name"


#  Interview-Level Answer
# When a Python file is executed directly, __name__ is set to "__main__".
# When the same file is imported as a module, __name__ is set to the module name.