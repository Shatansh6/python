# try:
#     a = 10
#     b = 0

#     print(a / b)

# except:
#     print("Cannot divide by zero")

# print("Program Finished")



# try:
#     age = int(input("Enter Age: "))
#     print(age)

# except:
#     print("Please enter a valid number.")



# try:
#     num = int(input("Enter Number: "))
#     print(100 / num)

# except ZeroDivisionError:
#     print("Cannot divide by zero.")

# except ValueError:
#     print("Please enter only numbers.")


# try:
#     num = int(input("Enter Number: "))

# except ValueError:
#     print("Invalid Input")

# else:
#     print("You entered:", num)


# try:
#     print(10 / 0)

# except:
#     print("Error")

# finally:
#     print("Program Closed")


# age = 15

# if age < 18:
#     raise Exception("Age must be 18 or above.")

balance = 5000

try:
    amount = int(input("Enter Withdrawal Amount: "))

    if amount > balance:
        raise Exception("Insufficient Balance")

    balance -= amount

    print("Withdrawal Successful")
    print("Remaining Balance:", balance)

except ValueError:
    print("Please enter a valid amount.")

except Exception as e:
    print(e)

finally:
    print("Thank you for using our ATM.")