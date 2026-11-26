#Conditional Statements in Python 
num = int(input("Enter any number : "))

if num>0:
    print("Positive")
else:
    print("Negative")

if num>0:
    print("Positive")

if num<0:
    print("Negative")

if num == 0:
    print("Zero")



a, b, c = map(int, input("Enter three numbers : ").split())

if a==b and a==c:
    print("All numbers are same : ")
else:
    if a>b:
        if a>c:
            print(a," is greater ")
        else:
            print(c," is greater ")
    else:
        if b>c:
            print(b," is greater ")
        else:
            print(c," is greater ")



marks = int(input("Enter ur marks : "))
if marks>0 and marks<=100:
    if marks<35:
        print("Fail")
    elif marks<50:
        print("Passed with D grades ")
    elif marks<75:
        print("Passed with C grades ")
    elif marks<85:
        print("Passed with B grades ")
    elif marks<95:
        print("Passed with A grades ")
    else:
        print("Passed with A+ grades\nU r a briliant Student..")
else:
    print("Invalid Marks !!!")