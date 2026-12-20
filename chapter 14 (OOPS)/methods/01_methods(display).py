# A method is:
# a function written inside a class that works on the object’s data.

# First Method (display)

class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def display(self):   # A method always uses self to access or change the data of the object that called it.
        # print("Name:", self.name)
        # print("Age:", self.age)
        # print("Marks:", self.marks)
        print(f"Hello, I am {self.name}, I am {self.age} years old and I got {self.marks} in Mathematics.")

s1 = Student("Sayan", 22, 90)
s2 = Student("Saiful", 24, 85)

s1.display()

print("--------")

s2.display()


# A method = a function written inside a class
# AND it uses the object’s data via self

#A method always uses self to access or change the data of the object that called it.
# (That is exactly what: “works on the object’s data” means).

# If a variable is created with self. → always use self.
# If it comes as a parameter → never use self.