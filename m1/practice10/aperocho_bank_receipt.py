import os
from datetime import datetime

RECEIPT_FOLDER = "receipts"

def create_receipt(acc, transct_type, amnt):
    now = datetime.now()
    tstp = now.strftime("%Y-%m-%d %H:%M:%S")
    ref = now.strftime("%Y%m%d%H%M%S")

    masked = acc.account_num[-4:].rjust(
        len(acc.account_num), "*"
    )

    text = (
        "================================\n"
        "        APEROCHOBANK - ATM\n"
        "           E-RECEIPT\n"
        "================================\n"
        f"Reference No.: {ref}\n"
        f"Date/Time    : {tstp}\n"
        f"Account Name : {acc.account_name}\n"
        f"Account No.  : {masked}\n"
        f"Account Type : {acc.get_accounttype()}\n"
        "--------------------------------\n"
        f"Transaction  : {transct_type}\n"
        f"Amount       : ₱{amnt:,.2f}\n"
        f"Balance After: ₱{acc.check_balance():,.2f}\n"
        "================================\n"
        "   Thank you for banking with us!\n"
    )

    os.makedirs(RECEIPT_FOLDER, exist_ok=True)
    filename = f"receipt_{acc.account_num}_{ref}.txt"

    with open(
        os.path.join(RECEIPT_FOLDER, filename),
        "w",
        encoding="utf-8"
    ) as file:
        file.write(text)

    return text, filename

""" 
######### Learning Signature ######### 
Programmed by: Aperocho, Lance Gavriel
Date Submitted: December 17, 2026
 
Program Description: This program showcases an balance module that returns the balance to the caller.
Reflection: I learned how to make use of return, which will be necessary when modules load this file.

AI Usage
[ ] No AI Assistance – Completed independently without AI.
[/] AI as Support Tool – Used AI for explanations, syntax, or minor corrections.
[ ] AI as Collaborative Partner – Used AI to design, structure, or co-create significant code.
"""