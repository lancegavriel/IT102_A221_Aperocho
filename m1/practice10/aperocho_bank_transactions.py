from datetime import datetime

TRSCTN_FILE = "transactions.txt"

def record_transactions(
        acc,
        transct_type,
        amnt
    ):
    tstp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with open(
        TRSCTN_FILE,
        "a"
    ) as file:
        file.write(
            f"Timestamp: {tstp}\n"
        )
        file.write(
            f"Account Number: "
            f"{acc.account_num}\n"
        )
        file.write(
            f"Account: "
            f"{acc.account_name}\n"
        )
        file.write(
            f"Account Type: "
            f"{acc.get_accounttype()}\n"
        )
        file.write(
            f"Transaction: "
            f"{transct_type}\n"
        )
        file.write(
            f"Amount: "
            f"₱{amnt:.2f}\n"
        )
        file.write(
            f"Balance After: "
            f"₱{acc.check_balance():.2f}\n"
        )
        file.write("\n")

def get_transactions():
    transactions = []

    try:
        with open(
            TRSCTN_FILE,
            "r"
        ) as file:
            lines = file.readlines()
    except FileNotFoundError:
        return transactions

    curr = {}
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if line.startswith("Timestamp:"):
            curr["timestamp"] = (
                line
                .replace(
                    "Timestamp:",
                    ""
                )
                .strip()
            )
        elif line.startswith("Account Number:"):
            curr["account_num"] = (
                line
                .replace(
                    "Account Number:",
                    ""
                )
                .strip()
            )
        elif line.startswith("Account:"):
            curr["account"] = (
                line
                .replace(
                    "Account:",
                    ""
                )
                .strip()
            )
        elif line.startswith("Account Type:"):
            curr["account_type"] = (
                line
                .replace(
                    "Account Type:",
                    ""
                )
                .strip()
            )
        elif line.startswith("Transaction:"):
            curr["transaction"] = (
                line
                .replace(
                    "Transaction:",
                    ""
                )
                .strip()
            )
        elif line.startswith("Amount:"):
            amount_text = (
                line
                .replace(
                    "Amount: ₱",
                    ""
                )
                .replace(
                    ",",
                    ""
                )
                .strip()
            )

            try:
                curr["amount"] = float(
                    amount_text
                )
            except ValueError:
                curr["amount"] = 0.0
        elif line.startswith("Balance After:"):
            balance_text = (
                line
                .replace(
                    "Balance After: ₱",
                    ""
                )
                .replace(
                    ",",
                    ""
                )
                .strip()
            )

            try:
                curr["balance_after"] = (
                    float(balance_text)
                )

            except ValueError:

                curr["balance_after"] = 0.0

            if (
                "timestamp" in curr
                and
                "account_num" in curr
                and
                "transaction" in curr
                and
                "amount" in curr
            ):

                transactions.append(
                    curr.copy()
                )

            curr = {}

    return transactions

def get_withdrawn_today(account_num):
    today = datetime.now().strftime("%Y-%m-%d")
    total = 0.0

    for trans in get_transactions():
        if (
            trans.get("account_num") == account_num
            and trans.get("transaction") == "Withdraw"
            and trans.get("timestamp", "").startswith(today)
        ):
            total += trans.get("amount", 0.0)

    return total            
""" 
######### Learning Signature ######### 
Programmed by: Aperocho, Lance Gavriel
Date Submitted: December 17, 2026
 
Program Description: This program showcases a view history module which basically reads the transactions text file and provides the data back to the caller.
Reflection: I learned how to make use of try and except, as a way to deal with potential errors.

AI Usage
[ ] No AI Assistance – Completed independently without AI.
[/] AI as Support Tool – Used AI for explanations, syntax, or minor corrections.
[ ] AI as Collaborative Partner – Used AI to design, structure, or co-create significant code.
"""