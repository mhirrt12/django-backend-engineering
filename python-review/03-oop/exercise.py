class Student:
    def __init__(self, name,age,department):
        self.name = name;
        self.age = age;
        self.department= department;
    def display_info(self):
        print(f"my name is {self.name} and {self.age} years old {self.department} student");
        
student1 = Student("kalidan",21,"sw").display_info();   
student2 = Student("sara",21,"sw").display_info(); 
 
print(student1);
print(student2);



class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        if amount<0:
            print("pls enter exact amount")
        self.balance += amount
        print(f"Deposited {amount}. New balance: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance: {self.balance}")
    def get_balance(self):
        return self.balance

withdrawal_account = BankAccount("123456789", 1000)
withdrawal_account.deposit(500)
withdrawal_account.withdraw(200)   
print(f"Current balance: {withdrawal_account.get_balance()}") 


class Person:
    def __init__(self,name,age):
        self.name=name;
        self.age=age;


class Student(Person):
    def __init__(self,student_id):
        super.__init__()
        self.student_id=student_id;
          
class Teacher(Person):
    def __init__(self,subject):
      super.__init__()
      self.subject= subject;



from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass
class CashPayment(Payment):
    def pay(self, amount):
        print(f"Paid {amount} in cash")
class MobilePayment(Payment):
    def pay(self, amount):
        print(f"Paid {amount} using mobile payment")