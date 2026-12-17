from abc import ABC, abstractmethod

class BankAccount(ABC):
    def __init__(
            self,
            account_num,
            name,
            pin,
            starting_balance
    ):
        self.account_num = account_num
        self.account_name = name

        # > encapsulation
        self._pin = pin
        self._balance = starting_balance


    # > encapsulation
    def check_balance(self):
        return self._balance
        
    def deposit(self, amount):
        if amount <= 0:
            return False

        self._balance += amount
        return True
        
    def withdraw(self, amount):
        if 0 < amount <= self._balance:
            self._balance -= amount
            return True
        else:
            return False

    def verify_pin(self, pin):
        return self._pin == pin

    def get_pin(self):
        return self._pin
    
    def set_pin(self, new_pin):
        self._pin == new_pin

    # > abstraction

    @abstractmethod
    def get_accounttype(self):
        pass

# > inheritance
class SavingsAcc(BankAccount):
    # > polymorphism
    def get_accounttype(self):
        return "Savings Account"

class StudentAcc(BankAccount):
    # > polymorphism
    def get_accounttype(self):
        return "Student Account"
    
""" 
######### Learning Signature ######### 
Programmed by: Aperocho, Lance Gavriel
Date Submitted: December 17, 2026
 
Program Description: This program utilises four pillars of OOP and initiates bank accounts (savings and student), 
with newly added features such as account number and PIN.
Reflection: I learned how to make use of OOP pillars such as Abstraction, inheritance (for classes), and polymorphism,
combining all four of them 

AI Usage
[ ] No AI Assistance – Completed independently without AI.
[/] AI as Support Tool – Used AI for explanations, syntax, or minor corrections.
[ ] AI as Collaborative Partner – Used AI to design, structure, or co-create significant code.
"""