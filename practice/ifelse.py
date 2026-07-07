# if-else

age = 20

if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")

# login system
username = "admin"
password = "1234"

if username == "admin" and password == "1234":
    print("Login Successful")
else:
    print("Invalid Username or Password")


# real world example

print("College Admission")

name = "Shatansh"
percentage = 91
entrance_exam = True
documents_verified = True

if percentage >= 90:

    print("Eligible based on percentage")

    if entrance_exam:

        print("Entrance Exam Qualified")

        if documents_verified:
            print("🎉 Admission Confirmed")
        else:
            print("Upload Documents")

    else:
        print("Entrance Exam Not Qualified")

else:
    print("Admission Rejected")


# pass

for i in range(5):

    if i == 2:
        pass

    print(i)

print("Finished")

def add_employee():
    print("Employee Added")

def delete_employee():
    pass

def update_employee():
    pass

def search_employee():
    pass
delete_employee();
add_employee();