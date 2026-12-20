# Built-in Modules 

# math Module

# What is math module?
# The math module provides mathematical functions and constants.


#  Step 1: Import
# import math


#  Most Important Functions 
#  1. sqrt() → Square root
# import math
# print(math.sqrt(16))

#  Output: 4.0


#  2. pow() → Power
# import math
# print(math.pow(2, 3))

#  Output: 8.0


#  3. ceil() → Round UP
# import math
# print(math.ceil(4.2))

#  Output: 5

#  4. floor() → Round DOWN
# import math
# print(math.floor(4.8))

#  Output: 4

#  5. factorial() → Factorial
# import math
# print(math.factorial(5))

#  Output: 120


#  Important Constants
#  1. math.pi
# import math
# print(math.pi)

#  Output: 3.141592653589793

#  2. math.e
# import math
# print(math.e)

#  Output: 2.718281828459045

#  Shortcut (Better way)
# from math import sqrt, pi
# print(sqrt(25))
# print(pi)

# Mini practice 
import math
print(math.floor(5.9) + math.ceil(5.1))


# floor() → always goes down ⬇️
# ceil() → always goes up ⬆️



# random Module

# Step 1: Import
# import random

# 1. randint(a, b) → random integer
import random
print(random.randint(1, 10))

# Output:
# (any number between 1 and 10)

#  Includes both 1 and 10


# 2. random() → float between 0 and 1
import random
print(random.random())

# Output:
# 0.0 to 1.0


# 3. choice() → random element
names = ["Sayan", "Disha", "Rahul"]

print(random.choice(names))

# Output:
# (any one name randomly)


# 4. shuffle() → shuffle list
nums = [10, 2, 3, 4]

random.shuffle(nums)
print(nums)

# Output:
# (random order list)



# Mini practice
import random
print(random.randint(5, 5))


# Quick Insight (Interview Tip)
# If both values are same:

# random.randint(x, x)

#  Output will always be x


# datetime Module

# What is datetime?
# Used to work with date and time

# Step 1: Import
# import datetime


# 1.a. Current Date & Time
import datetime

now = datetime.datetime.now()
print(now)  # Output: 2026-04-27 01:33:29.749952


# 1.b. Get only date
import datetime
today = datetime.datetime.now().date()

print(today)  # Output: 2026-04-27


# 1.c. Get only time
import datetime

currentTime = datetime.datetime.now().time()
print(currentTime)  # Output: 01:44:18.900215


# 2. Create Custom Date 
import datetime

d = datetime.datetime(2003, 7, 26)
print(d)  # Output: 2003-07-26 00:00:00



# 3. Access Year, Month, Day

# Access Year 
import datetime

currentYear = datetime.datetime.now().year
print(currentYear)    # Output: 2026


# Access Month 
import datetime

currentMonth = datetime.datetime.now().month
print(currentMonth)  # Output: 4


# Access Day 
import datetime

currentDay = datetime.datetime.now().day
print(currentDay)       # Output: 27


# 4. Format Date
import datetime

formattedDate = datetime.datetime.now().strftime("%d-%m-%Y")
print(formattedDate)        # Output: 27-04-2026


# 5. Format Hour 
import datetime

formattedHour = datetime.datetime.now().strftime("%H")
print(formattedHour)    # Output: 01


# 6. Format Minute 
import datetime

formattedMin = datetime.datetime.now().strftime("%M")
print(formattedMin)   # Output: 59


# 7. Format Second 
import datetime

currentSec = datetime.datetime.now().strftime("%S")
print(currentSec)   # Output: 42



# Mini challenges
# 1.
import datetime

now = datetime.datetime.now()
print(now.year)   # Output: 2026


# 2.
from datetime import datetime

now = datetime.now()
print(now.month)  # Output: 4


# 3.
from datetime import datetime

now = datetime.now()
print(now.day)  # Output: 27
