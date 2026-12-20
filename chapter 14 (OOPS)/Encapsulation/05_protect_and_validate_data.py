# Use encapsulation to protect and validate data:

class Student:
    def __init__(self, name):
        self.name = name
        self.__grade = 0

    def set_grade(self, grade):
        if grade < 0 or grade > 100:
            print("Grade must be between 0 and 100")
            return
        self.__grade = grade

    def get_grade(self):
        return self.__grade
    
    def get_status(self):
        if self.__grade >= 60:
            return "Passed"
        else:
            return "Failed"

s1 = Student("Sayan")
s1.set_grade(70)
print(s1.get_grade())
print(s1.get_status())