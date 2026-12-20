# Hybrid Inheritance
# Hybrid Inheritance is the combination of Hierarchical and Multiple Inheritance.


# Diagram
    #           Employee
    #          /        \
    #         ▼          ▼
    #   Developer     Manager
    #          \        /
    #           ▼      ▼
    #           TeamLead



class Employee:
    def show_details(self):
        print("Employee details")


class Developer(Employee):
    def code(self):
        print("Writing code")


class Manager(Employee):
    def manage(self):
        print("Managing team")


class TeamLead(Developer, Manager):
    def lead(self):
        print("Leading Projects")


t = TeamLead()

t.show_details()
t.code()
t.manage()
t.lead()

# Output: 
# Employee Details
# Writing Code
# Managing Team
# Leading Project


# Why is this Hybrid?

# Let's identify the inheritance types.

# First Part
# Employee
#    /     \
# Developer Manager

# This is Hierarchical Inheritance.

# Second Part
# Developer
#      \
#       \
#     TeamLead
#       /
# Manager

# This is Multiple Inheritance.

# Since we combined:
# Hierarchical
# Multiple

# it becomes Hybrid Inheritance.