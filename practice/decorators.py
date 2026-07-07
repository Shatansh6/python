def decorator(func):

    def wrapper():
        print("Transaction Initiated")
        func()
        print("Transaction Completed")

    return wrapper


def hello():
    print(".....Executing all steps of Transaction....")


hello1 = decorator(hello)

hello1()

# using @ symbol

def decorator(func):

    def wrapper():
        print("Transaction Initiated")
        func()
        print("Transaction Completed")

    return wrapper


@decorator
def hello():
    print(".....Executing all steps of Transaction....")


hello()