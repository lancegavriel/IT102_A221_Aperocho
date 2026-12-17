from aperocho_bank_account import (
    SavingsAcc,
    StudentAcc
)

import aperocho_bank_storage

def vldate_pin(pin):
    if not pin.isdigit():
        return False

    if len(pin) != 4:
        return False

    return True

def reg_acc(
        name,
        account_num,
        pin,
        confirm_pin,
        account_type,
        starting_balance
):
    name = name.strip()
    account_num = account_num.strip()
    pin = pin.strip()
    confirm_pin = confirm_pin.strip()

    if name == "":
        return None, "Please enter your name."

    if account_num == "":
        return None, "Please enter an account number."

    if aperocho_bank_storage.account_exists(
        account_num
    ):

        return None, "Account number already exists."

    if not vldate_pin(pin):

        return None, (
            "PIN must contain exactly "
            "4 digits."
        )

    if pin != confirm_pin:

        return None, (
            "PIN confirmation does not match."
        )

    if starting_balance < 0:

        return None, (
            "Starting balance cannot be negative."
        )

    if account_type == "Savings Account":

        account = SavingsAcc(
            account_num,
            name,
            pin,
            starting_balance
        )

    else:

        account = StudentAcc(
            account_num,
            name,
            pin,
            starting_balance
        )

    aperocho_bank_storage.save_acc(
        account
    )

    return account, "Registration successful."


def login_acc(
    account_num,
    pin
):

    account_num = account_num.strip()
    pin = pin.strip()

    account = (
        aperocho_bank_storage.find_acc(
            account_num
        )
    )

    if account is None:

        return None, (
            "Invalid account number or PIN."
        )

    if not account.verify_pin(pin):

        return None, (
            "Invalid account number or PIN."
        )

    return account, "Login successful."

def change_pin(
    account,
    old_pin,
    new_pin,
    confirm_pin
):
    old_pin = old_pin.strip()
    new_pin = new_pin.strip()
    confirm_pin = confirm_pin.strip()

    if not account.verify_pin(old_pin):
        return False, "Current PIN is incorrect."

    if not vldate_pin(new_pin):
        return False, "New PIN must contain exactly 4 digits."

    if new_pin != confirm_pin:
        return False, "PIN confirmation does not match."

    if new_pin == old_pin:
        return False, "New PIN must be different from the current PIN."

    account.set_pin(new_pin)
    aperocho_bank_storage.update_acc(account)

    return True, "PIN changed successfully."
            
""" 
######### Learning Signature ######### 
Programmed by: Aperocho, Lance Gavriel
Date Submitted: December 17, 2026
 
Program Description: This program showcases a withdraw module which removes money from the balance and logs it down in a text file.
Reflection: I learned how to make use of datetime and make the module log in the timestamp in the transactions file as to when was an action was triggered.

AI Usage
[/] No AI Assistance – Completed independently without AI.
[ ] AI as Support Tool – Used AI for explanations, syntax, or minor corrections.
[ ] AI as Collaborative Partner – Used AI to design, structure, or co-create significant code.
"""