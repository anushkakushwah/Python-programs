class Employee:
    company = "NewData"
    def __init__(self,id,name):
        self.name = name
        self.id = id

e1 = Employee(101,"Ayush")
print("-------------------------------------")
print(e1.id)
print(e1.name)
print(e1.company)
print ("--------------------------------")
print(Employee.company)
# print(Employee.id) #class instance ko call nhi kr paa rhi



print("============================================================")
class Employee:
    company = "NewData"
    id = 1234
    def __init__(self,name):
        self.name = name

e1 = Employee("Ayush")
print("-------------------------------------")
print(e1.id)
print(e1.name)
print(e1.company)
print ("--------------------------------")
print(Employee.company)
print(Employee.id) 


print("============================================================")
class Employee:
    # def __init__(self,id,name):
    #     self.name = name
    #     self.id = id
    def getdata(self): #setter
        self.id = int(input("Enter id:"))
        self.name = input("Enter name:")
    def display(self):
        print("Emp id:", self.id)
        print("Emp name:", self.name)
# e1 = Employee(4312, "Anushka")
e1 = Employee()
e1.getdata()
e1.display()
#Classmethod
#instancemethod
#staticmethod
#instantmethod(self)
#@classmethod
#@static method

class Employee:
    #variable
    company = "New Data Ltd."
    def __init__(self, id, name):
        #instant variable
        self.id = id
        self.name = name
        #instant method
        def display(self):
            print("Top id:", self.id)
            print("Top name:", self.name)
            print()
        @classmethod
        def data(cls):
            print(cls.company)
        @staticmethod
        def greet():
            print("Hello welcome to the class...!")
e1.Employee(12, "Aksh")
e1.display()
Employee.data()
Employee.greet()
# self.a --> public
# self.___b -> protected
# self.__c -> private

class Account:
    def __init__(self, accno, name, balance):
        self.accno = accno
        self._name =name
        self.__balance = balance
        a = Account(1234, "Rudra", 1450)
        print(a.accno)
        print(a.balance)
        print(a._name)
        print(a.__balance)