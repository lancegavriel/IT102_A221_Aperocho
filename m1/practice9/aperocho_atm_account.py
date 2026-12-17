class Account:
    def __init__(self, name, starting_balance):
        self.account_name = name
        self._balance = starting_balance

    def check_balance(self):
        return self._balance
        
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            
            return True
        else:
            return False
        
    def withdraw(self, amount):
        if 0 < amount <= self._balance:
            self._balance -= amount
            return True
        else:
            return False

""" 
######### Learning Signature ######### 
Programmed by: Aperocho, Lance Gavriel
Date Submitted: December 15, 2026
 
Program Description: This program showcases an Account class that includes all the ATM functions needed by other modules.
Reflection: I learned how to make use of return, which will be necessary when modules load this file.

AI Usage
[/] No AI Assistance – Completed independently without AI.
[ ] AI as Support Tool – Used AI for explanations, syntax, or minor corrections.
[ ] AI as Collaborative Partner – Used AI to design, structure, or co-create significant code.
"""