# What is a Scope? 
# Scope = where a variable can be used or accessed 

# Python follows LEGB rule
# L -> Local 
# E -> Enclosing 
# G -> Global 
# B -> Built-in 

# Python checks variables in this order 
# Local -> Enclosing -> Global -> Built-in 



# Local Scope 
# A variable created inside a function belongs to the local scope of that function, and can only be used inside that function.

def test():
    x = 10
    print(x)

test()

# Output: 10

# x is created inside the function 
# So x is Local 

# ❌ Error Example
# def test():
#     x = 10

# test()
# print(x)

# ❌ Output:

# NameError: x is not defined

#  Because x exists only inside the function



# Global Scope 
# A variable created in the main body of the Python code is a global variable and belongs to the global scope.
# Global variables are available from within any scope, global and local.

x = 100

def test():
    print(x)

test()

# Output: 100
# Function can access global variables 


# Modifying Global Variable 
x = 100

def test():
    x = 200  # New Local variable
    print(x)

test()
print(x)

# Output 
# 200
# 100

# Inside function -> local x
# Outside -> global x unchanged


# To modify global variable (using Global Keyword)

# If you need to create a global variable, but are stuck in the local scope, you can use the global keyword.
# The global keyword makes the variable global.

x = 100

def test():
    global x
    x = 200

test()
print(x)  # Output : 200



# Enclosing Scope 
# This happens in nested functions 
def outer():
    x = 50

    def inner():
        print(x)
    
    inner()

outer()
# Output: 50

# inner() does not have x 
# so it looks in outer() -> enclosing scope 



# nonlocal keyword 
# The nonlocal keyword is used to work with variables inside nested functions. 
# The nonlocal keyword makes the variable belong to the outer function.

# Without nonlocal 
def outer():
    x = 50

    def inner():
        x = 100
        print(f"Inner: {x}")

    inner()
    print(f"Outer: {x}")

outer()

# Output 
# Inner: 100
# Outer: 50


# Why this happens? 
# inside inner(): 
x = 100

# Python creates a new local variable x 
# It does not touch the outer's x

# So: 
# inner x -> 100
# outer x -> still 50



# Now with nonlocal 
def outer():
    x = 50

    def inner():
        nonlocal x 
        x = 100
        print(f"Inner: {x}")

    inner()
    print(f"outer: {x}")

outer()

# Output 
# Inner: 100
# outer: 100


# What nonlocal Actually does 
# nonlocal x means:

# Don't create a new local variable
# Use the variable from the nearest enclosing function 


# Step-by-Step Execution
# Step 1:
# x = 50   # inside outer()

# Step 2:
# inner() starts

# nonlocal x

# Python checks:

# Is x in inner? ❌

# Is x in outer? ✅ YES

#  So it links to outer’s x

# Step 3:
# x = 100

# This modifies outer’s x

# Step 4:
# print("Outer:", x)

# Now outer’s x = 100

#  Visual Understanding

# Without nonlocal:

# inner x → separate variable
# outer x → unchanged

# With nonlocal:

# inner x ───────▶ outer x (same variable)


# Important rules 
# Rule 1 : nonlocal only works with enclosing scope (function inside function)

# Rule 2: It does not work with global 
# Wrong: 
# x = 10
# def func1():
#     nonlocal x  # Error


# Rule 3: For global we use : global x 


# compare: local vs nonlocal vs global 
# Keyword         Works on 
# local(default)  current function 
# nonlocal        outer function 
# global          global variable   


