# Defining Variables For Indian Railway System

train_name = "Rajdhani Express"
train_number = 12301
ticket_price = 2450.50
is_ac_available = True
seat_number = [1, 2, 3, 4, 5]

# Showing the Details using print function

# print("Train Name: ",train_name)
# print("Train Number: ",train_number)
# print("Ticket Price: ",ticket_price)
# print("AC Availability: ",is_ac_available)
# print("Seat Number: ",seat_number)

# show The data types of the variable using type functions

# print("The data type of train_name: ",type(train_name))
# print("The data type of train_number: ",type(train_number))
# print("The data type of ticket_price: ",type(ticket_price))
# print("The data type of is_ac_available: ",type(is_ac_available))
# print("The data type of seat_number: ",type(seat_number))


# Getting passenger information

# print("=== Indian Railway Booking System ===")
# passenger_name = input("Enter Pasenger name: ")
# age = int(input("Enter Age: "))
# destination = input("Enter Destination: ")

# Display booking confirmation
# print("\n=== Booking Details ===")
# print(f"Passenger: {passenger_name}")
# print(f"Age: {age}")
# print(f"Destination: {destination}")
# print("Booking Confirmed!")


# Arthimetic Operators
# base_price = 1500
# service_charge = 100
# total_price = base_price + service_charge 

# print(f"Base Price: ₹{base_price}")
# print(f"Service Charge: ₹₹{service_charge}")
# print(f"Total Price: ₹{total_price}")

# Comparison Opertors
# passenger_age = 25
# senior_citizen_age = 60
# is_senior = passenger_age >= senior_citizen_age

# print(f"\nIs passenger senior citizen? {is_senior}")

# Logical Operators
# has_ticket = True
# has_id_proof = True
# can_board = has_ticket and has_id_proof

# print(f"can Board Train? {can_board}")

# Control Flow - If Statement
# Age based pricing

# age = int(input("Enter passenger age: "))

# if age < 5:
#     price = 0
#     category = "Infant (Free)"
# elif age < 12:
#     price = 750
#     category = "Child (50% discount)"
# elif age >= 60:
#     price = 1200
#     category = "Senior Citizen (20% discount)"
# else:
#     price = 1500
#     category = "Adult"

# print(f"Category: {category}")
# print(f"Ticket Price: ₹{price}")

# For Loop - Display available trains

# trains = [
#     {"name": "Rajdhani Express",
#      "number": "12301",
#      "destination": "New Delhi"},
#     {"name": "Shatabi Express",
#      "number": "12001",
#      "destination": "Chennai"},
#     {"name": "Duronto Express",
#      "number": "12291",
#      "destination": "Mumbai"},
# ]

# print("Available Trains: ")
# for train in trains:
#     print(f"{train['number']} -{train['name']} to {train['destination']} ")

# While loop - Booking system menu


# print("\n=== Booking Menu ===")
# choice = 0

# while choice != 3:
#     print("1. Book Ticket")
#     print("2. Check Status")
#     print("3. Exit")
#     choice = int(input("Enter your choice: "))

#     if choice == 1:
#         print("Booking Ticket.........")
#     elif choice == 2:
#         print("Checking Status")
#     elif choice == 3:
#         print("Thank you for using Indian Railways!")
#     else:
#         print("Invalid choice!")

# Ticket Price Calculator

# def calculate_ticket_price(distance,class_type):
#     base_rate = 0.5

#     if class_type =="Sleeper":
#         multiplier = 1.0
#     elif class_type == "AC 3 Tier":
#         multiplier = 1.5
#     elif class_type == "AC 2 Tier":
#         multiplier = 2.0
#     elif class_type == "AC 1 Tier":
#         multiplier = 3.0
#     else:
#         multiplier = 1.0

#     price = distance * base_rate * multiplier
#     return round(price,2)

# distance = 250
# class_type = "AC 3 Tier"
# price = calculate_ticket_price(distance,class_type)

# print(f"Price for {distance}km in {class_type}:₹{price}")

# Ticket Booking
# def book_ticket(passenger_name,age,destination,class_type = "Sleeper"):
#     ticket = {
#         "Passenger Name":passenger_name,
#         "Age":age,
#         "Destination":destination,
#         "Booking ID":f"BK{hash(passenger_name)% 10000:04d}"
#     }
#     return ticket

# def get_passenger_details(*args,**kwargs):
#     print("Positional arguments:",args)
#     print("Keyword arguments:",kwargs)

# ticket1 = book_ticket("Murti Sawant",22,"Mumbai")
# ticket2 = book_ticket("Neha Sardar",21,"Delhi","AC 3 Tier")

# print("\nTicket 1:",ticket1)
# print("Ticket 2:",ticket2)

# get_passenger_details("Murti Sawant",22,"Mumbai",class_type ="Sleeper",meal_preference = "Veg")

# Trains details using build in function
# train = [
#     {"name":"Rajdhani","Price":2500,"Duration":16},
#     {"name":"Shatabdi","Price":1500,"Duration":8},
#     {"name":"Duronto","Price":2000,"Duration":26},
# ]

# #  map'
# train_names = list(map(lambda x: x['name'], train ))
# print(f"\nTrain Names: {train_names}")

# # Filter
# affordable_trains = list(filter(lambda x: x['Price'] < 2200, train ))
# print("Affordable Trains: ",[t["name"] for t in affordable_trains])

# # sorted
# sorted_by_price = sorted(train,key=lambda x: x["Price"])
# print("Sorted by Price: ",[t["name"]for t in sorted_by_price])

# class Train:
#     def __init__(self,train_number,name,source,destination,total_seats):
#         self.train_number = train_number
#         self.name = name
#         self.source =source
#         self.destination = destination
#         self.total_seats =total_seats
#         self.available_seats = total_seats

#     def display_info(self):
#         print(f"{self.train_number} - {self.name}")
#         print(f"Route:{self.source} to {self.destination}")
#         print(f"Available Seats: {self.available_seats}/{self.total_seats}")

#     def book_seats(self):
#         if self.available_seats >0:
#             self.available_seats -= 1
#             return True
#         return False

# train1 = Train(12301,"Rajdhani Express","Howrah","New Delhi",500)
# train2 = Train(12001,"Shatabdi Express","Chennai","Bangalore",400)

# print("==Train Information==")
# train1.display_info()
# print()
# train2.display_info

# print("\n==Booking Tickets==")

# if train1.book_seats():
#     print("Seat Booked successfully in Rajdhani Express!")
#     train1.display_info()


# Inheritance 

# class Train:
#     def __init__(self,train_number,name,source,destination):
#         self.train_number = train_number
#         self.name = name
#         self.source =source
#         self.destination = destination

#     def get_info(self):
#         return f"{self.train_number} - {self.name}"

# class ExpressTrain(Train):
#     def __init__(self, train_number, name, source, destination,max_speed):
#         super().__init__(train_number, name, source, destination)
#         self.max_speed = max_speed

#     def get_info(self):
#         base_info = super().get_info()
#         return f"{base_info} (Max Speed: {self.max_speed} km/h)"


# class PassengerTrain(Train):
#     def __init__(self, train_number, name, source, destination,stops):
#         super().__init__(train_number, name, source, destination)
#         self.stops = stops

#     def get_info(self):
#         base_info = super().get_info()
#         return f"{base_info} (Stops: {len(self.stops)})"

# express =  ExpressTrain(12301,"Rajdhani Express","Howrah","New Delhi",130)
# passenger = PassengerTrain(11001,"Intercity Express","Mumbai","Pune",["Lonavla","Khandala"])

# print("==Train Types==")
# print(f"Express Train: {express.get_info()}")
# print(f"Passenger Train: {passenger.get_info()}")

# Encapsulation

# class BankAccount:
#     def __init__(self,account_number,initial_balance=0):
#         self._account_number = account_number #protected attribute
#         self.__balance = initial_balance      #privet attribute

#     @property
#     def balance(self):
#         return self.__balance

#     @property
#     def account_number(self):
#         return self._account_number

#     def deposite(self,amount):
#         if amount > 0:
#             self.__balance += amount
#             print(f"Deposited Amount: ₹{amount}. New Balance: ₹{self.__balance}")
#         else:
#             print("Invalid Amount!!")

#     def withdraw(self,amount):
#         if 0 < amount <= self.__balance:
#             self.__balance -= amount
#             print(f"Withdrawn Amount: ₹{amount}. New Balance: ₹{self.__balance}")
#         else:
#             print("Invalid withdrawwal or insufficient funds!!")

# print("==Bank Account==")

# account = BankAccount("IR123456789")
# account.deposite(1000)
# account.withdraw(550)
# account._account_number
# print("Current Balance: ₹",account.balance)

# class Ticket:
#     def __init__(self,passenger_name,train_number,seat_number):
#         self.__passenger_name = passenger_name
#         self.__train_number = train_number
#         self.__seat_number = seat_number
#         self.__is_confirmed = False

#     def confirm_ticket(self):
#         self.__is_confirmed = True

#     def Details(self):
#         status = "Confirmed" if self.__is_confirmed else "Pending"
#         return {
#             "Passenger: ":self.__passenger_name,
#             "Train: ":self.__train_number,
#             "Seat_Number: ":self.__seat_number,
#             "Status: ":status
#         }

# print("\n== Ticket ==")
# ticket = Ticket("Janhavi Thakur",12301,"A5")
# print("Before Confirmation: ",ticket.Details())
# ticket.confirm_ticket()
# print("After Confirmation: ",ticket.Details())

# polymorphism

# class PaymentMethod:
#     def process_payment(self,amount):
#         raise NotImplementedError("Sub-class most implement Abstract Method")

# class CreditCard(PaymentMethod):
#     def process_payment(self,amount):
#         return f"Processing {amount} via Credit Card."

# class DebitCard(PaymentMethod):
#     def process_payment(self,amount):
#         return f"Processing {amount} via Debit Card."

# class UPI(PaymentMethod):
#     def process_payment(self,amount):
#         return f"Processing {amount} via UPI."

# class NetBanking(PaymentMethod):
#     def process_payment(self,amount):
#         return f"Processing {amount} via NetBanking ."    

# def make_payment(payment_method,amount):
#     return payment_method.process_payment(amount)

# print("== Payment Method ==")

# payments = [
#     CreditCard(),
#     DebitCard(),
#     UPI(),
#     NetBanking(),
# ]

# for payment in payments:
#     print(make_payment(payment,1500))

# magic method

# class Ticket:
#     def __init__(self,pnr,passenger_name):
#         self.pnr = pnr
#         self.passenger_name =passenger_name

#     def __str__(self):
#         return f"Ticket(pnr: {self.pnr}, Passenger: {self.passenger_name})"

#     def __repr__(self):
#             return f"Ticket(pnr: {self.pnr}, Passenger: {self.passenger_name})"

#     def __eq__(self, other):
#          if isinstance(other,Ticket):
#               return self.pnr == other.pnr
#          return False

# print("== Ticket Magic Methods == ")

# ticket1 = Ticket("1234567890","Apurva Thakur")
# ticket2 = Ticket("1234567891","Janhavi Thakur")
# ticket3 = Ticket("1234567890","Janhavi Thakur")

# print(f"User-Friendly: {ticket1}")
# print(f"Developer-Friendly: {repr(ticket2)}")
# print(f"Ticket1 == Ticket2: {ticket1 == ticket2}")
# print(f"Ticket1 == Ticket3: {ticket1 == ticket3}")