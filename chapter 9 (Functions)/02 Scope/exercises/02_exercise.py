# What will be the output ?

x = 10

def outer():
    x = 20

    def inner():
        print(x)

    inner()

outer()

# The output will be 20 

# Step-by-step (LEGB Rule)

# When print(x) runs inside inner():

# 1️⃣ Local (inner)
# Is x inside inner()? ❌ No
# 2️⃣ Enclosing (outer)
# Is x inside outer()? ✅ Yes → x = 20

# 👉 Python stops here (does NOT go to global)

# 3️⃣ So output is:
# 20
# 🔥 Important Concept

# 👉 Python always checks in order:

# Local → Enclosing → Global → Built-in

# 👉 The first match wins

# ⚠️ What if outer didn’t have x?

x = 10

def outer():
    def inner():
        print(x)

    inner()

outer()

# 👉 Now:

# Local ❌

# Enclosing ❌

# Global ✅

# Output:

# 10