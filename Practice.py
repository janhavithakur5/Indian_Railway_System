# train_name = "Vande Bharat"
# train_number = 20902
# ticket_price = 3045.40
# is_ac_available = True
# seat_number = [ 1, 2, 3, 4, 5, 6 ]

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


# class myclass:
#     total_students = 9

#     def __init__(self,name,age):
#         self.name=name
#         self.age=age

#     def info(self):
#         print(f"{self.name} is {self.age} years old!")
# stdl=myclass("Neha",22)
# std2=myclass("Murti",22)
# std3=myclass("Janhavi",21)
# std1.info()
# std1.total_students
# std2.total_students
# myclass.total_students
# print(std1)



















# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks

#     def calculate_grade(self):
#         try:
#             avg = sum(self.marks)/len(self.marks)
#             if avg >= 90:
#                 return "A+"
#             if avg >= 75:
#                 return "A"
#             if avg >= 60:
#                 return "B"
#             else:
#                 return "C"
#         except ZeroDivisionError:
#             return "No marks Entered!"

# # Using the class
# s1 = Student("Siddhika",[85,90,80])
# print(f"{s1.name}'s  Grade: {s1.calculate_grade()}")
                    
# class FileReader:
#     @staticmethod
#     def read_file(filename):
#         try:
#             with open(filename,"r") as file:
#                 return file.read()
#         except FileNotFoundError:
#             return  "File not found. Please check the file path."   
# print(FileReader.read_file("Sample.txt"))                  
                    


# class BankAccount:
#     def __init__(self,balance,owner):
#         self.__balance = balance
#         self.owner = owner     

#     def deposite(self,amount) :
#         if amount <= 0:
#             raise ValueError("Deposite must be positive")
#         self.__balance += amount

#     def get_balance(self):
#         return self.__balance

# try:
#     acc = BankAccount("Janhavi",100000)
#     acc.deposite(1000)
# except ValueError as e:
#     print("Transaction failed: ", e)  


# class Shape:
#     def area(self):
#         raise NotImplementedError("Subclass must implement this method!")

# class Circle(Shape):
#     def __init__(self,radius):
#         self.radius = radius
#     def area(self):
#         return 3.14 * self.radius**2

# class Square(Shape):
#     def __init__(self,side):
#         self.side = side 
#     def area(self):
#         return self.side**2

# def show_area(shape):
#     try:
#         print(f"Area: {shape.area()}")
#     except Exception as e:
#         print("Error:", e)

# show_area(Circle(5))
# show_area(Square(4))


# class Employee:
#     company = "TechCorp"

#     def __init__(self,name,salary):
#         self.name = name
#         self.salary = salary

#     @classmethod
#     def change_company(cls,new_name):
#         cls.company = new_name

# def validate_salary(emp):
#     try:
#         if emp.salary < 0 :
#             raise ValueError("Invalid salary")
#         print(f"{emp.name} works at {emp.company} and earns ₹{emp.salary}")

#     except ValueError as e:
#         print("Error:",e)

# e1 = Employee("Siddhika",85000)
# e2 = Employee("Janhavi",80000)
# print(e1.company)
# print(e2.company)
# print(e1.name)
# print(e2.name)
# Employee.change_company("NextGenTech")
# print(e1.company)
# print(e2.company)
# validate_salary(e1)

# class Engine:
#     def start(self):
#         print("Engine started")

# class Car:
#     def __init__(self,brand):
#         self.brand = brand
#         self.engine = Engine()

#     def drive(self):
#         try:
#             self.engine.start()
#             print(f"{self.brand} car is moving....")
#         except AttributeError:
#             print("Car has no engine!")

# my_car = Car("Bentley") 
# my_car.drive()

# class GPS:
#     def location(self):
#         return "Current location: Mumbai"

# class Music:
#     def play(self):
#         print("Playing music..... ")

# class SmartCar(GPS,Music):
#     def start_trip(self):
#         try:
#             print(self.location())
#             self.play()
#             print("Trip strated successfully!")
#         except Exception as e:
#             print("Error during trip:",e)
#         finally:
#             print("System shutting down safely.")

# car = SmartCar()
# car.start_trip()


# Vector 
# class Vector:
#     def __init__(self,x,y):
#         self.x = x
#         self.y = y

#     def __add__(self, other):
#         if not isinstance(other, Vector):
#             raise TypeError("Can only add vector to vector")
#         return Vector(self.x + other.x, self.y + other.y)

#     def __str__(self):
#         return f"({self.x},{self.y})"

# try:
#     v1 = Vector(2,3)
#     v2 = Vector(4,1)
#     print(v1 +v2)
#     print(v1 + 10)
# except TypeError as e:
#     print("Error:",e)

# from abc import ABC, abstractmethod
# class Payment(ABC):
#     @abstractmethod
#     def make_Payment(self, amount):
#         pass

# class CreditCard(Payment):
#     def make_payment(self, amount):
#         if amount <= 0:
#             raise ValueError("Invalid payment amount!")
#         print(f"Paid ₹{amount} using Credit Card.")

#     def process_payment(payment_method,amount):
#         try:
#             payment_method.make_Payment(amount)
#         except Exception as e:
#             print("Payment Failed:", e)

# p= CreditCard()
# process_payment(p,1000)
# process_payment(p, -500)


# from abc import ABC, abstractmethod

# class Payment(ABC):
#     @abstractmethod
#     def make_payment(self, amount):
#         pass


# class CreditCard(Payment):
#     def make_payment(self, amount):
#         if amount <= 0:
#             raise ValueError("Invalid payment amount!")
#         print(f"Paid ₹{amount} using Credit Card.")


# def process_payment(payment_method, amount):
#     try:
#         payment_method.make_payment(amount)
#     except Exception as e:
#         print("Payment Failed:", e)


# p = CreditCard()

# process_payment(p, 1000)
# process_payment(p, -500)


# factorial
# def factorial(n):
#    if n == 0:
#      return 1
#    return n * factorial(n - 1)

# print(factorial(5))


# Fibonacci 
# def fibonacci(n):
#     if n <= 1:
#         return  n
#     return fibonacci(n - 1) + fibonacci(n-2)
# fibonacci(5)

# print(fibonacci(5))


# def sum_of_detais(n):
#     if n  ==0:
#         return 0
#     return n % 10 +sum_of_detais(n // 10)
# print(sum_of_detais(1234))

# def is_palidrom(s):
#     if s == s[::-1]:
#         return "True"
#     return "Failed"
# print(is_palidrom("Janhavi"))
# print(is_palidrom("radar"))

# 1. Nessted if elif else with logistic operations

# age = 25
# income = 50000
# credit_score = 700

# if age < 18:
#     print("Minor")
# elif age >= 18 and age < 30:
#     if income >= 40000 and credit_score > 650:
#         print("Eligible for young adult loan")
#     elif income < 40000 or credit_score <= 650:
#         print("Not eligible for loan")
#     else:
#         print("Needs review")

# else:
#     print("Adult applicant")

# 2. Nested loops with break
# 6. looping through dictionsry with condition
# student = {
#     "Belle": 85,
#     "Moana": 55,
#     "Merinda": 95,
#     "Mulan": 65
# }

# for name,score in student.items():
#     if score < 60:
#         print(f"{name} has failed")
#     elif score >=90:
#         print(f"{name} is outstanding")
#     else:
#         print(f"{name} passed")

# 8. loop over list of dictionaries with multiple conditions
# employees = [
#     {"name": "Neha", "dept": "IT", "salary": 60000},
#     {"name": "Murti", "dept": "HR", "salary": 40000},
#     {"name": "Janhavi", "dept": "IT", "salary": 750000}
# ]

# for emp in employees:
#     if emp["dept"] == "IT" and emp["salary"] > 50000:
#         print(f"{emp['name']} is senior IT staff")
#     elif emp["dept"] == "HR" or emp["salary"] < 50000:
#          print(f"{emp['name']} is HR or Low salary")
#     else:
#         print(f"{emp['name']} is normal staff")

# 9. Looping with enumerate and multiple conditions
# fruits = ["apple","banana","cherry","watermelon","lichi","orange","date"]
# for idx, fruit in enumerate(fruits):
#     if idx % 2 == 0:
#         print(f"even index fruit: {fruit}")
#     else:
#         print(f"Odd index fruit: {fruit} ")


#  exception handling

# class InvalidAgeError(Exception):
#     pass

# def register_voter(age):
#     if age < 18:
#         raise InvalidAgeError("Age must be 18 or above to register")
#     print("Voter register successfully")

# try:
#     register_voter(19)
# except InvalidAgeError as e:
#     print("Register Failed: ", e) 

# class NegativeValueError(Exception):
#     def __init__(self,value,message="Negative values are not allowed"):
#         self.value = value
#         self.message = message
#         super().__init__(f"{message}:{value}")

# def square_root(x):
#     if x < 0:
#         raise NegativeValueError(x)
#     return x ** 0.5

# try:
#     result = square_root(-25)
# except NegativeValueError as e:
#     print(f"Error: {e}, Value: {e.value}")


# class BankingError(Exception):
#     pass

# class InsufficientFundError(BankingError):
#     def __init__(self, balance, withdraw_amount):
#         self.balance =  balance
#         self.withdraw_amount = withdraw_amount
#         super().__init__(f"Balance: ₹{balance} , Withdrawal: ₹{withdraw_amount}")

# class InvalidAccountError(BankingError):
#     pass

# def withdraw(balance, amount):
#     if balance < amount:
#         raise InsufficientFundError(balance,amount)
#     print("Withdrawal Successful")

# try:
#     withdraw(500, 2000)
# except BankingError as e:
#     print("Bank Error:", e)


# import logging

# logging.basicConfig(level=logging.ERROR)

# class FileProcessingError(Exception):
#     def __init__(self, filename,msg):
#         self.filename = filename
#         super().__init__(f"{msg} | File: {filename}")

# def process_file(name):
#     try:
#         with open(name, 'r') as f:
#             return f.read()
#     except FileNotFoundError as e:
#         logging.error(f"File not found: {name}")
#         raise FileProcessingError(name, "Unable to process file") from e

# try:
#     process_file("data.txt")
# except FileProcessingError as e:
#     print("Caught custom exception:", e)


# class EcommerceError(Exception): pass
# class PaymentFailedError(EcommerceError): pass
# class OutOfStockError(EcommerceError): pass
# class InvalidCouponError(EcommerceError): pass

# def place_order(item,stock,coupon=None):
#     if stock <=0:
#         raise OutOfStockError(f"{item}is out of stock")
#     if coupon and coupon != "DISCOUNT50":
#         raise InvalidCouponError(f"coupon {coupon} is invalid")
#     if not process_payment():
#         raise PaymentFailedError("Payment could not be completed")
#     print("Order placed successfully!")

# def process_payment():
#     import random 
#     return random.choice([True, False])

# try:
#     place_order("Laptop", stock=10, coupon="SAVE20")
# except EcommerceError as e:
#     print("Order Error: ", e)

# class ValidationError(Exception): pass
# class MissingFieldError(ValidationError): pass
# class InvalidEmailError(ValidationError): pass

# def validate_user(user):
#     errors = []
#     if not user.get("name"):
#         errors.append(MissingFieldError("Missing name"))
#     if "@" not in user.get("email",""):
#         errors.append(InvalidEmailError("Invalid email format"))
#     if errors:
#         raise ExceptionGroup("Validation failed", errors)

# try:
#     validate_user({"email": "userexample.com"})
# except* MissingFieldError as e:
#     print("Missing field Error:", e)
# except* InvalidEmailError as e:
#     print("Invalid email errors: ", e)



