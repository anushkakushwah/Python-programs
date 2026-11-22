# def display(*args):
#     for i in args:
#         print(type(args))
#     print()
# display(12, "Jay")
# display(34, "Raj", 23)
# display(24,"Nayan", 23.56, 77)

#**kwargs - variable length keyword arguments -- internally stored as a dictionary
def display(**kwargs):
    for i in kwargs.items():
        print(i)
display(roll = 24, name = "Nayan", age = 23, marks = 56.77)

#
# def display(**kwargs):
#     for i in kwargs.items():
#         print(i,":",kwargs[i])
# display(roll = 24, name = "Nayan", age = 23, marks = 56.77)

def display(**nums):
    sum = 0
    for i in nums:
        sum +=nums[i]
    print("Addition is :", sum)
display(a= 10, b= 20, c= 30, d = 40)

#lambda function. -- anonymous function -- to define oneline function
#lambda argument : expression
#it is used to create one line function
add = lambda a,b : a+b #this return the value
print(add(10,20))
square = lambda n : n*n
print(square(4))

evenodd = lambda x : "Even" if x%2==0 else "Odd"
print(evenodd(5))

maximum = lambda a,b : a if a>b else b
print(maximum(10,20))
print(maximum(44,23))
