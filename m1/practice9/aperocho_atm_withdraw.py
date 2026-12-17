from datetime import datetime

def withdraw_money(acc, amnt):
    if amnt <= 0:
        return False

    succ = acc.withdraw(amnt)

    if succ:
        timestp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        with open("transactions.txt", "a") as file:
            file.write(
                f"Timestamp: {timestp}\n"
            )
            file.write(
                f"Account: {acc.account_name}\n"
            )
            file.write(
                f"Transaction: Withdraw\n"
                        )
            file.write(
                f"Amount: ₱{amnt:.2f}\n"
            )

        return True

    return False
            
""" 
######### Learning Signature ######### 
Programmed by: Aperocho, Lance Gavriel
Date Submitted: December 15, 2026
 
Program Description: This program showcases a withdraw module which removes money from the balance and logs it down in a text file.
Reflection: I learned how to make use of datetime and make the module log in the timestamp in the transactions file as to when was an action was triggered.

AI Usage
[/] No AI Assistance – Completed independently without AI.
[ ] AI as Support Tool – Used AI for explanations, syntax, or minor corrections.
[ ] AI as Collaborative Partner – Used AI to design, structure, or co-create significant code.
"""