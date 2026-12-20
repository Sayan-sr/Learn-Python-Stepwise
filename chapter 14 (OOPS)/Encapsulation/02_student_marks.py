# Student marks 

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    def set_marks(self, marks):
        if marks < 0 or marks > 100:
            print("Invalid Marks")
            return
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    
s1 = Student("Rahul", 85)
print(s1.get_marks())

s1.set_marks(110)   # invalid
print(s1.get_marks())

s1.set_marks(95)
print(s1.get_marks())

# Key takeaways 

# Encapsulation = data + methods + protection
# Use __ to make data private
# Access private data via methods
# Prevent invalid changes