# args

# example 1
def add(*args):
    print(args)

add(10, 20, 30, 40, 50)


# example 2
def add(*args):

    total = 0

    for num in args:
        total += num

    return total

print(add(10, 20))
print(add(10, 20, 30))
print(add(10, 20, 30, 40))


# kwargs

# example 1 
def student(**kwargs):

    print(kwargs)

student(
    name="Shatansh",
    age=22,
    city="Burhanpur"
)

# example2
def student(**kwargs):

    for key, value in kwargs.items():
        print(key, ":", value)

student(
    name="Shatansh",
    age=22,
    college="LNCT",
    internship="Python"
)


# example of using args and kwargs simultainously

def order_pizza(size, *toppings, **details):
    print(f"Ordered a {size} pizza with the following toppings:")

    for topping in toppings:
        print(f"- {topping}")

    print("\nDetails of the order are:")

    for key, value in details.items():
        print(f"- {key}: {value}")


order_pizza(
    "large",
    "pepperoni",
    "olives",
    delivery=True,
    tip=5
)


