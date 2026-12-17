from datetime import datetime

def deposit_money(account, amount):
    if amount <= 0:
        return False

    succ = account.deposit(amount)

    if succ:
        timestp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        with open("transactions.txt", "a") as file:
            file.write(
                f"Timestamp: {timestp}\n"
            )
            file.write(
                f"Account: {account.account_name}\n"
            )
            file.write(
                f"Transaction: Deposit\n"
                        )
            file.write(
                f"Amount: ₱{amount:.2f}\n"
            )

        return True

    return False
            
""" 
######### Learning Signature ######### 
Programmed by: Aperocho, Lance Gavriel
Date Submitted: December 15, 2026
 
Program Description: This program showcases a deposit module which adds money into the balance and logs it down in a text file.
Reflection: I learned how to make use of datetime and make the module log in the timestamp in the transactions file as to when was an action was triggered.

AI Usage
[/] No AI Assistance – Completed independently without AI.
[ ] AI as Support Tool – Used AI for explanations, syntax, or minor corrections.
[ ] AI as Collaborative Partner – Used AI to design, structure, or co-create significant code.
"""