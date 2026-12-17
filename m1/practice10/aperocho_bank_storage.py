from aperocho_bank_account import (
    SavingsAcc,
    StudentAcc
)

USER_FILE = "users.txt"

def account_exists(account_num):
    try:
        with open(
            USER_FILE,
            "r"
        ) as file:
            for line in file:
                if line.startswith("Account Number:"):
                    saved_num = (
                        line.replace("Account Number:", "").strip()
                    )

                    if saved_num == account_num:
                        return True
    except FileNotFoundError:
        return False

    return False


def save_acc(account):
    with open(
        USER_FILE,
        "a"
    ) as file:
        file.write(
            f"Account Number: "
            f"{account.account_num}\n"
        )

        file.write(
            f"Account Name: "
            f"{account.account_name}\n"
        )

        file.write(
            f"PIN: "
            f"{account.get_pin()}\n"
        )

        file.write(
            f"Account Type: "
            f"{account.get_accounttype()}\n"
        )

        file.write(
            f"Balance: "
            f"{account.check_balance():.2f}\n\n"
        )
def load_acc():
    accounts = []
    try:
        with open(
            USER_FILE,
            "r"
        ) as file:
            lines = file.readlines()
    except FileNotFoundError:
        return accounts

    curr = {}

    for line in lines:
        line = line.strip()
        if not line:
            continue
        if line.startswith("Account Number:"):
            curr["account_num"] = (
                line.replace("Account Number:", "").strip()
            )
        elif line.startswith("Account Name:"):
                    curr["account_name"] = (
                        line.replace("Account Name:", "").strip()
                    )
        elif line.startswith("PIN:"):
                    curr["pin"] = (
                        line.replace("PIN:", "").strip()
                    )
        elif line.startswith("Account Type:"):
                    curr["account_type"] = (
                        line.replace("Account Type:", "").strip()  
                    )
        elif line.startswith("Balance:"):
                    balance_text = (
                        line.replace("Balance:", "").strip()
                    )
                    curr["balance"] = float(
                          balance_text
                    )

                    if (
                        "account_num" in curr
                        and
                        "account_name" in curr
                        and
                        "pin" in curr
                        and
                        "account_type" in curr
                    ):

                        if (
                            curr["account_type"]
                            == "Savings Account"
                        ):

                            account = SavingsAcc(
                                curr["account_num"],
                                curr["account_name"],
                                curr["pin"],
                                curr["balance"]
                            )

                        else:
                            account = StudentAcc(
                                curr["account_num"],
                                curr["account_name"],
                                curr["pin"],
                                curr["balance"]
                            )

                        accounts.append(account)

                    curr = {}

    return accounts

def find_acc(account_num):

    accounts = load_acc()

    for account in accounts:

        if (
            account.account_num
            == account_num
        ):

            return account

    return None


def update_acc(account):

    accounts = load_acc()

    with open(
        USER_FILE,
        "w"
    ) as file:

        for saved_account in accounts:

            if (
                saved_account.account_num
                == account.account_num
            ):

                saved_account = account

            file.write(
                f"Account Number: "
                f"{saved_account.account_num}\n"
            )

            file.write(
                f"Account Name: "
                f"{saved_account.account_name}\n"
            )

            file.write(
                f"PIN: "
                f"{saved_account.get_pin()}\n"
            )

            file.write(
                f"Account Type: "
                f"{saved_account.get_accounttype()}\n"
            )

            file.write(
                f"Balance: "
                f"{saved_account.check_balance():.2f}\n\n"
            )


""" 
######### Learning Signature ######### 
Programmed by: Aperocho, Lance Gavriel
Date Submitted: December 17, 2026
 
Program Description: This program showcases a deposit module which adds money into the balance and logs it down in a text file.
Reflection: I learned how to make use of datetime and make the module log in the timestamp in the transactions file as to when was an action was triggered.

AI Usage
[/] No AI Assistance – Completed independently without AI.
[ ] AI as Support Tool – Used AI for explanations, syntax, or minor corrections.
[ ] AI as Collaborative Partner – Used AI to design, structure, or co-create significant code.
"""