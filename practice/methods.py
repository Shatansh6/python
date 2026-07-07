# STRING METHODS
name = "shatansh patel   "

print("Original :",name)

# Remove spaces
print("Strip :",name.strip())

# Uppercase
print("Upper :",name.upper())

# Lowercase
print("Lower :",name.lower())

# Title Case
print("Title :",name.title())

# Capitalize first letter
print("Capitalize :",name.capitalize())

# Replace
print("Replace :",name.replace("patel", "sharma"))

# Find
print("Find 'patel' :",name.find("patel"))

# Count
print("Count of 'a' :",name.count("a"))

# Startswith
print("Startswith :",name.strip().startswith("sha"))

# Endswith
print("Endswith :",name.strip().endswith("patel"))

# Split
sentence = "Python Java MERN React"

print(sentence.split())




# LIST METHODS

cart = ["Laptop", "Mouse", "Keyboard"]

print("Original Cart")
print(cart)

# Append
cart.append("Monitor")
print("\nAfter Append")
print(cart)

# Insert
cart.insert(1, "Headphones")
print("\nAfter Insert")
print(cart)

# Remove
cart.remove("Mouse")
print("\nAfter Remove")
print(cart)

# Pop
removed_item = cart.pop()

print("\nRemoved Item :", removed_item)
print(cart)

# Extend
cart.extend(["Pen Drive", "Webcam"])

print("\nAfter Extend")
print(cart)

# Sort
cart.sort()

print("\nSorted")
print(cart)

# Reverse
cart.reverse()

print("\nReverse")
print(cart)

# Count
numbers = [10,20,30,10,40,10]

print("\nCount of 10 :", numbers.count(10))

# Index
print("Index of 30 :", numbers.index(30))

# Copy
new_cart = cart.copy()

print("\nCopied List")
print(new_cart)

# Clear
new_cart.clear()

print("\nAfter Clear")
print(new_cart)




# SET METHODS

student_ids = {101,102,103,104}

print("Original Set")
print(student_ids)

# Add
student_ids.add(105)

print("\nAfter Add")
print(student_ids)

# Remove
student_ids.remove(102)

print("\nAfter Remove")
print(student_ids)

# Discard
student_ids.discard(500)

print("\nDiscard 500")
print(student_ids)

# Another Set
new_students = {104,105,106,107}

# Union
print("\nUnion")
print(student_ids.union(new_students))

# Intersection
print("\nIntersection")
print(student_ids.intersection(new_students))

# Copy
copy_set = student_ids.copy()

print("\nCopied Set")
print(copy_set)

# Clear
copy_set.clear()

print("\nAfter Clear")
print(copy_set)