# # # List
# states = ["Maharashtra","Kerala","Punjab","Tamil Nadu","Gujarat"]
# print("Original List: ", states)

# # #  Add Element
# states.append("Karnataka")
# states.insert(2,"Rajasthan") #insert at index
# print("After Append & Insert: " , states)

# # Extend with another list
# states.extend(["Goa","Bihar"])
# print("After Extend: ",states)

# #  Remove elements
# states.remove("Punjab")   # remove specific element
# popped = states.pop()     # remove last element
# print("Removed Elements:", popped)
# print("After Remove & Pop:",states)


# # sorting & reversing
# states.sort()
# print("Sorted List:",states)
# states.reverse()
# print("Reversed List:", states)

# # index & count
# print("Index of Kerala:", states.index("Kerala"))
# print("Count of Kerala:", states.count("Kerala"))

# # Copy & Clear 
# copy_states = states.copy()
# print("Copied List:",copy_states)
# states.clear()
# print("Cleared List:", states)

# # Tuple 
# cities = ("Mumbai","Delhi","Bengaluru","Chennai","Kolkata","Mumbai")
# print("Tuple:",cities)

# # Count
# print("Count of Mumbai:",cities.count("Mumbai"))

# # Index
# print("Index of Chennai:",cities.index("Chennai"))

# #  Length
# print("Length: ",len(cities))

# # Membership
# print("Delhi in tuple?","Delhi" in cities)

# # Min & Max (alphabetical)
# print("Min:",min(cities))
# print("Max:",max(cities))

# Dictionary

# capitals = {
#     "Maharashtra":"Mumbai",
#     "Kerala":"Thiruvananthapuram",
#     "Tamil Nadu": "Chennai",
#     "Gujrat":"Gandhinagar"
# }
# print("Dictionary:",capitals)

# # Get & Access
# print("Capital of Kerala:",capitals.get("Kerala"))

# # Keys, Values< Items
# print("States:",capitals.keys())
# print("Capitals:",capitals.values())
# print("Pairs:",capitals.items())

# # Updates & Add
# capitals.update({"Karnataka":"Bengaluru"})
# capitals["Punjab"] = "Chadigarh"
# print("After Update:", capitals)


# # Remove
# capitals.pop("Tamil Nadu")   #remove by key
# capitals.popitem()           #remove last inserted
# print("After Pop & Popitem: ",capitals)

# #Copy & Clear
# copy_caps = capitals.copy()
# capitals.clear()
# print("Copied:",copy_caps)
# print("Cleared:",capitals)

# SET
# languages ={"Hindi","English","Marathi","Tamil","Telgu"}
# print("Original Set:",languages)

# # Add & Remove
# languages.add("Gujarati")
# languages.discard("English")
# print("After Add & Discard:",languages)

# # Remove (error if not present)
# languages.remove("Hindi")

# # Set Operations
# south = {"Tamil","Telgu","Kannada"}
# print("Union:",languages.union(south))
# print("Intersection:",languages.intersection(south))
# print("Difference:",languages.difference(south))
# print("Symmetric Difference:",languages.symmetric_difference(south))

# # Copy & Clear
# copy_lang = languages.copy()
# languages.clear()
# print("Copied:",copy_lang)
# print("Cleared:",languages)








    
    


















