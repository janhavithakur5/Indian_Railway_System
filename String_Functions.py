# import string
# import re

# while True:
#     FirstName = input('Enter your First Name: ')

#     if all(char in string.ascii_letters for char in FirstName) and FirstName.istitle():
#         print("Entered firstname is {}".format(FirstName))
#         break

#     else:
#         print("Invalid FirstName, First Letter should be capital!")

# while True:
#     LastName = input('Enter your Last Name: ')

#     if all(char in string.ascii_letters for char in LastName) and LastName.istitle():
#         print(f"Entered lastname is {LastName}")
#         break

#     else:
#        print("Invalid LastName!")




# while True:
#     Contact = input('Enter your Contact Number: ')

#     if all(char in string.digits for char in Contact)  and len(Contact)==10:
#         print(f"Entered Contact Number is : {Contact}")
#         break

#     else:
#        print("Invalid Entry!")


# while True:
#     Contact = input("Enter your contact number: ")

#     if all(char in string.digits for char in Contact) and len(Contact) == 10:
#         print(f"Entered contact number is: {Contact}")
#         break

#     else:
#         print("Invalid entry! Please enter a 10-digit number.")



# while True:
#     email = input('Entered the email in format of xyz@anywhere.com: ')

#     if re.match(r'^[\w\.-]+@[a-zA-Z0-9\.-]+\.[a-zA-Z]{2,}$', email):
#         print(f"Entered email is: {email}")
#         break

#     else:
#         print(f"""Entered email is: ( {email}) which is incoreect Format! Please enter a valid email address""")


# while True:
#     userName = input('Enter UserName: ')
#     if userName.istitle() and userName.isidentifier():
#         print("Enter userName is :", userName)
#         break

#     else:
#         print("Enter userName is: ", userName)
#         print("Invalid userName! The first letter should be capitalized and the word should end with alphabets with no spaces!")

# pattern = re.compile(r'^@[\w]+_\d+$')

# while True:
#     password = input('Enter Password: ')
#     if pattern.match(password):
#         print("Entered Password is: ", password)
#         break
#     else:
#         print("Invalid Password! Make sure the format is (i.e. @Abc_123) first letter must be capital !")
 
# lastMail = f"""
# User {FirstName} { LastName },
# Your email {email} has been successfully registered !!!!!!!!!!
# """
# print(lastMail)
