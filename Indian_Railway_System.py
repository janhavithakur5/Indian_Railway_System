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

