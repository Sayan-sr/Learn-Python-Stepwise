class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

class Student(Person):
    def __init__(self, name, age, marks):
        super().__init__(name, age)
        self.marks = marks

    def show_marks(self):
        print(f"Marks: {self.marks}")


s1 = Student("Sayan", 22, 90)

s1.display()
s1.show_marks()


# Why do we use super() in inheritance?

# When a child class defines its own constructor, it overrides the parent constructor. To initialize parent attributes, we explicitly call the parent constructor using super().