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