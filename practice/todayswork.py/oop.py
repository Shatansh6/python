# # attribute
# class StudentDetail:

#     def __init__(self):
#         self.name = "john"
#         self.age = 22

# student1 = StudentDetail()

# print(student1.name)
# print(student1.age)


# # self 
# class Student:

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

# student1 = Student("john", 22)
# student2 = Student("Rahul", 20)

# print(student1.name)
# print(student2.name)

# # Methods
# class Student:

#     def __init__(self, name):
#         self.name = name

#     def study(self):
#         print(self.name, "is studying Python")

# student = Student("Shatansh")

# student.study()

# # polymorphism
# # method overloading
# class Dog:

#     def sound(self):
#         print("Dog : Bark")


# class Cat:

#     def sound(self):
#         print("Cat : Meow")


# class Cow:

#     def sound(self):
#         print("Cow : Moo")


# animals = [Dog(), Cat(), Cow()]

# for animal in animals:
#     animal.sound()


# # method overriding
# class Animal:

#     def sound(self):
#         print("Animal Sound")

#         class Dog(Animal):
#             def sound(self):
#                 print("Bark")


# dog = Dog()

# dog.sound()



# # inheritance
# class Animal:

#     def eat(self):
#         print("Eating")

#     def sleep(self):
#         print("Sleeping")


# class Dog(Animal):
#     pass


# dog = Dog()

# dog.eat()
# dog.sleep()


# # example2
# class Person:

#     def introduce(self):
#         print("Hello")


# class Student(Person):
#     pass


# student = Student()

# student.introduce()


# # adding a new method
# class Animal:

#     def eat(self):
#         print("Eating")


# class Dog(Animal):

#     def bark(self):
#         print("Barking")


# dog = Dog()

# dog.eat()
# dog.bark()





# multilevel inheritance
class A:

    def display(self):
        print("Class A")


class B(A):
    pass


class C(B):
    pass


obj = C()

obj.display()


# encapsulation
class Employee:

    def __init__(self, name, salary):

        self.name = name

        self.__salary = salary

    def show_salary(self):
        print(self.__salary)

    def increase_salary(self, amount):

        if amount > 0:
            self.__salary += amount


emp = Employee("Shatansh", 50000)
# emp.show_salary()
# emp.increase_salary(10000)
# emp.show_salary()


# example 2
class Bank:

    def __init__(self):
        self.__balance = 1000

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient Balance")

    def show_balance(self):
        print("Balance:", self.__balance)

account = Bank()

account.deposit(500)
account.withdraw(2000)
account.show_balance()







# instance
class Student:

    def __init__(self, name):
        self.name = name


student1 = Student("Shatansh")
student2 = Student("Rahul")

print(student1.name)
print(student2.name)


class Car:

    def __init__(self, brand, color):
        self.brand = brand
        self.color = color


car1 = Car("BMW", "Black")
car2 = Car("Audi", "White")

print(car1.brand)
print(car2.brand)



# instance variable
class Student:

    def __init__(self, name, age):
        self.name = name      # Instance Variable
        self.age = age        # Instance Variable


student1 = Student("Shatansh", 22)
student2 = Student("Rahul", 20)

print(student1.name)
print(student2.name)



# class variable
class Student:

    college = "LNCT"      # Class Variable

    def __init__(self, name):
        self.name = name


student1 = Student("Shatansh")
student2 = Student("Rahul")

print(student1.college)
print(student2.college)



# local variable
class Student:

    def display(self):

        message = "Welcome"    # Local Variable

        print(message)


student = Student()

student.display()



# public private and protected = 
# public
class Student:

    def __init__(self):
        self.name = "Shatansh"      # Public Variable

    def display(self):              # Public Method
        print(self.name)

        student = Student()

print(student.name)

student.display()

# _protected
class Student:

    def __init__(self):
        self._name = "Shatansh"

    def _display(self):
        print(self._name)

        student = Student()

print(student._name)

student._display()



# __private

class Bank:

    def __init__(self):
        self.__balance = 5000

    def show_balance(self):
        print(self.__balance)


account = Bank()

account.show_balance()