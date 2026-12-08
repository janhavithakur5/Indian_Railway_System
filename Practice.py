train_name = "Vande Bharat"
train_number = 20902
ticket_price = 3045.40
is_ac_available = True
seat_number = [ 1, 2, 3, 4, 5, 6 ]

# print("Train Name: ",train_name)
# print("Train Number: ",train_number)
# print("Ticket Price: ",ticket_price)
# print("AC Availability: ",is_ac_available)
# print("Seat Number: ",seat_number)

# print("The data type of train_name: ",type(train_name))
# print("The data type of train_number: ",type(train_number))
# print("The data type of ticket_price: ",type(ticket_price))
# print("The data type of is_ac_available: ",type(is_ac_available))
# print("The data type of seat_number: ",type(seat_number))

# print("    *   ")
# print("   * *  ")
# print("  * * * ")
# print(" * * * * ")

# For Loop
# for i in range(0,11):
#     print(i)

# for i in range(1,21):
#     if i %2 ==0:
#         print(i)

# for i in range(1,21):
#     if i %2 != 0:
#         print(i)

# num = 5

# for i in range(1,11):
#     print(num, "x", i, "=", num*i)

# total = 0

# for i in range(1,11):
#     total = total + i
# print("Total: ",total)

# num = 5
# fact = 1

# for i in range(1,num + 1):
#     fact = fact * i

# print("Factorial: ", fact)


# chars = "Python"

# for char in chars:
#     print(char)

# names = ["Janhavi","Neha","Murti","Harsh",]

# for name in names:
#     print(name)

# num = [10,25,484,65,14,354,275,333,58.77]
# largest = num[0]

# for i in num:
#     if i > largest:
#         largest =  i

# print("The Largest number: ", largest)/

# text = "Hello! Good Morning"
# count = 0

# for char in text:
#     if char in "aeiou":
#         count += 1

# print("Number of Vowels: ",count)

# While Loop......

# i = 1
# while i <= 10:
#     print(i)
#     i += 1

# i = 1
# total = 0
# while i <= 10:
#     total += i
#     i += 1
# print("Total: ",total)

# num = 12345
# reverse = 0

# while num > 0:
#     digit = num % 10
#     reverse = reverse * 10 + digit
#     num //= 10
# print("Reverse number: ",reverse)


# num = 123456
# count = 0
# while num > 0:
#     num //= 10
#     count += 1
# print("The number of digit: ",count)

# correct_number = 7
# guess = int(input("Enter a number: "))

# while guess != correct_number:
#     print("Wrong Number!!")

#     guess = int(input("Enter a number: "))
# print("Correct Guess!!")

#  Loop Control Statements

# for i in range(20):
#     if i == 12:
#         break
#     print(i)

# for i in range(20):
#     if i == 12:
#         continue
#     print(i)

# def greet():
#     print("Hello Mister/Miss!!")

# greet()

# def greet():
#     name = input("Enter Your Name!: ")
#     print(f"Hello! {name}! How are you?")

# greet()

# def greet(name):
#     print(f"Hello! {name}! How are you?")

# greet("Coco")

# overloading
# def greet(name="Guest"):
#     print(f"Hello! {name}! How are you?")
# greet("Coco")

# def welcome():
#     print("Welcome to the Professional Course!!")
#     print("Lets Learn Data Science!! ")
# welcome()

# def age_verification():
#     age = int(input("Enter your age: "))

#     if age>=18:
#         print("Application for the License!!")
#     else:
#         print("Try Again Next Time")
# age_verification()

# def login(user_name):
#     password = input("Enter your password: ")
#     while password != "j@n#@v!":
#         print("Wrong Password!")
#         password = input("Enter Your Password!: ")

#     else:
#         print(f"Hello! {user_name}")
# login("Coco")


# def add(a,b):
#     return a+b

# def multiply(x,y):
#     print(x*y)

# add(2,3)
# multiply(2,3)

# print("Add:",add(2,3))
# print("Multiply:",multiply(2,3))

# def student(name,age):
#     print(f"{name} is {age} years old!")


# student(age=21,name="Janhavi")

# def total_score(*marks):
#     print("Marks:",marks)
#     print("Total Score:",sum(marks))
#     import numpy as np
#     print("Percentage:",np.mean(marks))
# total_score(85,97,99)

# def employee_details(**details):
#     for key,value in details.items():
#         print(key,":",value)

# employee_details(
#     Emp_name="Janhavi",
#     Age = 21,
#     Department= "IT",
#     Salary ="40k"
# )


class myclass:
    total_students = 9

    def __init__(self,name,age):
        self.name=name
        self.age=age

    def info(self):
        print(f"{self.name} is {self.age} years old!")
stdl=myclass("Neha",22)
std2=myclass("Murti",22)
std3=myclass("Janhavi",21)
std1.info()
std1.total_students
std2.total_students
myclass.total_students
print(std1
        