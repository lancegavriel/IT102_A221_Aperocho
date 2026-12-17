def analyze_transactions():
    try:
        with open("transactions.txt", "r") as file:
            lines = file.readlines()

    except FileNotFoundError:
        return {
            "total_transactions": 0,
            "deposits": 0,
            "withdrawals": 0,
            "total_deposited": 0,
            "total_withdrawn": 0,
            "average_transaction": 0,
            "latest_transaction": "None",
            "latest_timestamp": "None",
            "largest_transaction": 0,
        }
 
    transactions = []
    curr = {}
 
    for line in lines:
        line = line.strip()
        if not line:
            continue

        if line.startswith("Timestamp: "):
            curr["timestamp"] = (
                line.replace("Timestamp: ", "").strip()
            )
            

        elif line.startswith("Account: "):
            curr["account"] = (
                line.replace("Account: ", "").strip()
            )

        elif line.startswith("Transaction: "):
            curr["type"] = (
                line.replace("Transaction: ", "").strip()
            )

        elif line.startswith("Amount: "):
            amounttext = (
                line.replace("Amount: ₱", "").replace(",", "").strip()
            )

            try:
                curr["amount"] = float(amounttext)

            except ValueError:
                curr["amount"] = 0.0

        if "type" in curr and "amount" in curr:
            transactions.append(curr.copy())
            curr = {}
        

    # Analysis 1

    total_transactions = len(transactions)
    deposits = 0
    withdrawals = 0

    # Analysis 2
    total_deposited = 0
    total_withdrawn = 0
    largest_transaction = 0

    # Analysis 3
    latest_transaction = "None"
    latest_timestamp = "None"

    for trans in transactions:
        transactiontype = trans["type"]
        amnt = trans["amount"]

        if transactiontype == "Deposit":
            deposits += 1
            total_deposited += amnt

        elif transactiontype == "Withdraw":
            withdrawals += 1
            total_withdrawn += amnt

        if amnt > largest_transaction:
            largest_transaction = amnt

        latest_transaction = transactiontype

        if "timestamp" in trans:
            latest_timestamp = trans["timestamp"]

    if total_transactions > 0:
        total_amount = (
            total_withdrawn + total_deposited
        )

        average_transaction = (
            total_amount / total_transactions
        )
    else:
        average_transaction = 0

    return {
        "total_transactions": total_transactions,
        "deposits": deposits,
        "withdrawals": withdrawals,
        "total_deposited": total_deposited,
        "total_withdrawn": total_withdrawn,
        "average_transaction": average_transaction,
        "latest_transaction": latest_transaction,
        "latest_timestamp": latest_timestamp,
        "largest_transaction": largest_transaction,
    }


""" 
######### Learning Signature ######### 
Programmed by: Aperocho, Lance Gavriel
Date Submitted: December 16, 2026
 
Program Description: This program is a module meant to analyse any information that was logged in the transactions text file.
Reflection: I learned how to make use of try and except in various situations and scenarios and how to calculate and log the transaction information as well.

AI Usage
[/] No AI Assistance – Completed independently without AI.
[ ] AI as Support Tool – Used AI for explanations, syntax, or minor corrections.
[ ] AI as Collaborative Partner – Used AI to design, structure, or co-create significant code.
"""