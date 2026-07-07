# integer
age = 22
year = 2026
print(age)
print(type(age))


# float
height = 5.8
price = 99.99
print(height)
print(type(height))

# String
name = "Shatansh"
city = 'Ambikapur'

print(name)
print(type(name))

# boolean
is_logged_in = True
is_admin = False

print(is_logged_in)
print(type(is_logged_in))

# List
fruits = ["Apple", "Banana", "Orange"]

print(fruits)
print(type(fruits))

# Tuple
colors = ("Red", "Green", "Blue")

print(colors)
print(type(colors))


# Dictionary
student = {
    "name": "Shatansh",
    "age": 22,
    "city": "Ambikapur"
}

print(student)
print(type(student))


# Set
numbers = {1, 2, 3, 2, 1, 5}

print(numbers)



# list comprehension

# new_list = [expression for item in iterable]

numbers = [i * i for i in range(1, 6)]

print(numbers)

squares = [x * x for x in range(1, 6)]

even = [i for i in range(1,21) if i % 2 == 0]

print(even)