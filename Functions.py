# Functions: Is a block of code to perform a specific task.
# -> A function is useless until it is called.
# -> A function is used for repeating lines of code for multiple locations
# -> A function increases the reusablity of code.
# Types of Functions:
#    1. Pre defined: (print, input, int, type, len, max, min, sort)
#    2. User defined: Functions designed by user (developer)

# User Defined Functions:
#      Syntax of creating a function:
#           def name_of_function(p1, p2, ....):
#               body of a function
# 
#      syntax ofcalling a function:
#           name_of_function()


# def add():
#     print("Result is: ",4+5)

# def add():
#     x = int(input("Enter you num1: "))
#     y = int(input("Enter you num2: "))
#     print("Result is: ",x+y)


# def add(x:int,y:int):
#     print(x+y)


# def add(x:int,y:int):
#     return x+y


# result  = add(4,5)

# print(result)



# def calculator(a:int, b:int, operator:str):
#     if operator == "+":
#         return a+b
#     elif operator == "-":
#         return a-b
#     elif operator == "*":
#         return a*b
#     elif operator == "/":
#         if b !=0:
#             return a/b
#         else:
#             print("b should not be zero")
#             return None
#     else:
#         print("wrong operator")
#         return None


# print(calculator(5,0,"/"))




# def analyze_number(number):
#     nature = ''
#     EorO = ''
#     if number >0:
#         nature = "Positive"
#     elif number <0:
#         nature = "Nagetive"
#     else:
#         nature = "Zero"
#     if number %2 == 0:
#         EorO = "Even"
#     else:
#         EorO = "Odd"
        
#     return (nature, EorO)

# print(analyze_number(0))

# def list_statistics(numbers:list):
#     sum = 0
#     average = 0
#     max = 0
#     min = numbers[0]
#     positive_count = 0

#     for e in numbers:
#         sum += e
#         if e < min:
#             min = e
#         if e > max:
#             max = e
#         if e > 0:
#             positive_count +=1
#     average = sum/len(numbers)

#     return (max,min, sum, average, positive_count)


# userlist = input("Enter a list of numbers seperated by ',': ")
# mylist = [int(x) for x in userlist.split(",")]

# print(list_statistics(mylist))


def greeting(lname, fname="No FName is provided..."):
    print(f"welcome {fname} {lname}")

greeting("Yasir",fame = "Nawaz")
