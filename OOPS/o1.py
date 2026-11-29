# class student:
#     roll = 10
#     name = "Not given"
#     marks = 10.10
#     s1 = student()
#     print(s1.roll)
#     print(s1.name)
#     s2 = student()
#     s2.roll = 13
#     print(s2.roll)
#     print(s2.name)

class Student:
    #class variables
    roll = 10
    name = "Nnot given"
    marks = 100
    def __init__(self):
        print("Default / non parameterized constructor callled...!")
        #instance variable
        self.roll = 10
        self.name = "Not given"
        self.amrks = 100

    def __init__(self, roll, name, marks):
        print("Parameterized constructor called...!")
        self.roll = roll
        self.name = name
        self.amrks = marks

    def display(self):
        print(self.roll)
        print(self.name)
        print(self.marks)
s1 = Student(14, "Arjun", 15)
s2 = Student(15, "Akanksha", 10.10)
s1.display()
s2.display()

