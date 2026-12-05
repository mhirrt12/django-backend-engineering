# Object-Oriented Programming (OOP)
# By the end of this lesson, you should be able to:
#      1. Explain what OOP is and why developers use it.
#      2. Create classes and objects.
#      3. Understand constructors and attributes.
#      4. Work with instance and class methods.
#      5. Understand the four pillars of OOP.
#      6. Apply OOP to a realistic backend example.
# 1. What is Object-Oriented Programming?
# Object-Oriented Programming (OOP) is a programming approach that organizes code around objects rather than only functions.
# An object combines:
# - Data (attributes).
# - Behavior (methods).

# 2. Class vs Object
#       Class: A blueprint or template used to create objects.

#       Object: An actual instance created from a class.

#3. Creating your first Python class
class Student:
    pass


# class is the Python keyword for defining a class.
# Student is the class name.
# pass means do nothing for now.

#let's create objects:
student1 = Student()
student2 = Student()

print(student1)
print(student2)


# 4. Attributes and Methods
# A class contains attributes and methods.

# Attributes represent data about an object.

# Methods represent actions an object can perform.

class Student:

    def display_info(self):
        print("I am a student")

student1 = Student()
student1.display_info()
#out put 
    #I am a student
    
    


# 5. Understanding __init__()
# A constructor initializes an object when it is created.

# In Python, __init__() is the initializer method automatically called after an object is created.
# class Student:

def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("Kalkidan", 21)

print(student1.name)
print(student1.age)

# Output:
#     Kalkidan
#      21

#6. Instance attributes vs Class attributes
     #Instance attributes
     #These belong to individual objects.

class Student:

    def __init__(self, name):
        self.name = name


student1 = Student("Kalkidan")
student2 = Student("Abebe")

print(student1.name)
print(student2.name)

    #Class attributes
    #These belong to the class and are shared by instances unless overridden.
    
class Student:

    university = "Debre Berhan University"

    def __init__(self, name):
        self.name = name

student1 = Student("Kalkidan")
student2 = Student("Abebe")

print(student1.university)
print(student2.university)

# 7. Types of methods
# Python classes commonly use three method types.
    
   # A.instance methods
   # Operate on an individual object.

class Student:

    def __init__(self, name):
        self.name = name

    def introduce(self):
        return f"My name is {self.name}"


student = Student("Kalkidan")

print(student.introduce())

# B. Class methods
# Operate on the class itself.

# They use @classmethod and cls.

class Student:

    university = "DBU"

    @classmethod
    def change_university(cls, new_name):
        cls.university = new_name


Student.change_university("Addis Ababa University")

print(Student.university)

# C. Static methods
#A static method is a utility function placed inside a class. It does not automatically receive self or cls.

class Student:

    @staticmethod
    def is_adult(age):
        return age >= 18
print(Student.is_adult(21))



#Part 3 – The Four Pillars of OOP
  # 1.Encapsulation
#Encapsulation means keeping data and the methods that operate on that data together, while controlling how that data is accessed or modified.

class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance


account = BankAccount("Kalkidan", 1000)

account.deposit(500)

print(account.get_balance())

# 2. Inheritance
# Inheritance allows one class to reuse and extend the behavior of another class.
class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"My name is {self.name}"


class Student(Person):

    def study(self):
        return f"{self.name} is studying"


class Teacher(Person):

    def teach(self):
        return f"{self.name} is teaching"


student = Student("Kalkidan", 21)
teacher = Teacher("Abebe", 35)

print(student.introduce())
print(student.study())

print(teacher.introduce())
print(teacher.teach())


# Understanding super()
# Sometimes a child class needs to extend the parent's initialization.
class Person:

    def __init__(self, name):
        self.name = name
class Student(Person):

    def __init__(self, name, department):
        super().__init__(name)
        self.department = department
student = Student("Kalkidan", "Software Engineering")
print(student.name)
print(student.department)

# super().__init__(name) calls the parent class initializer.
# Backend connection: Django uses inheritance extensively, including class-based views and custom model classes.

# 3.Polymorphism
# Polymorphism means one interface, different implementations.
class Student:

    def work(self):
        return "Student is studying"


class Teacher:

    def work(self):
        return "Teacher is teaching"


class Administrator:

    def work(self):
        return "Administrator is managing"


people = [
    Student(),
    Teacher(),
    Administrator()
]

for person in people:
    print(person.work())
    
#All three objects have a method called work(), but each behaves differently.
# Backend connection: Different classes can implement the same method interface while providing different behavior.

# 4. Abstraction
     #Abstraction means hiding implementation details and exposing only the essential interface.
     #Python supports abstraction through abstract classes.
from abc import ABC, abstractmethod
class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass
class CashPayment(Payment):

    def pay(self, amount):
        return f"Paid {amount} using cash"
class MobilePayment(Payment):

    def pay(self, amount):
        return f"Paid {amount} using mobile money"
payment = CashPayment()
print(payment.pay(500))
#Backend connection: Abstraction helps us design consistent interfaces without exposing every implementation detail.
# 5. Composition – An important additional concept
# Composition means building a class using objects of other classes.
class Student:

    def __init__(self, name):
        self.name = name


class Department:

    def __init__(self, name):
        self.name = name
        self.students = []

    def add_student(self, student):
        self.students.append(student)


department = Department("Software Engineering")

student1 = Student("Kalkidan")
student2 = Student("Sara")

department.add_student(student1)
department.add_student(student2)

for student in department.students:
    print(student.name)