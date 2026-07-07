# non-parameterized function
def greet():
    print("Hello, Welcome to Python!")

greet()


#parameterized function
def greet(name):
    print("Hello", name)

greet("Shatansh")
greet("Rahul")


#multiple parameterized function
def introduce(name, age):
    print("Name:", name)
    print("Age:", age)
introduce("Shatansh", 22)


def add(a, b):
    return a + b
result = add(10, 20)
print(result)


def is_even(number):
    if number % 2 == 0:
        return True
    else:
        return False

print(is_even(8))
print(is_even(7))