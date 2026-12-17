import aperocho_bank_transactions

def analyze_transcns(
        account_num = None
):
    transactions = (
        aperocho_bank_transactions.get_transactions()
    )

    if account_num is not None:
        transactions = [
            transaction
            for transaction in transactions
            if transaction.get("account_num") == account_num
        ]

    # Analysis 1
    total_transactions = len(transactions)
    deposits = 0
    withdrawals = 0
    
    # Analysis 2
    total_deposited = 0.0
    total_withdrawn = 0.0
    
    # Analysis 3
    largest_transaction = 0.0
    average_transaction = 0.0
    latest_transaction = "None"
    latest_timestamp = "None"
    
    for trans in transactions:
        transctype = trans.get(
            "transaction",
            ""
        )

        amnt = trans.get(
            "amount",
            0.0
        )

        if transctype == "Deposit":
            deposits += 1
            total_deposited += amnt
    
        elif transctype == "Withdraw":
            withdrawals += 1
            total_withdrawn += amnt
    
        if amnt > largest_transaction:
            largest_transaction = amnt
    
        latest_transaction = (transctype)

        latest_timestamp = (
            trans.get(
                "timestamp",
                "None"
            )
        )


    if total_transactions > 0:

        total_transaction_amount = (
            total_deposited
            +
            total_withdrawn
        )

        average_transaction = (
            total_transaction_amount
            /
            total_transactions
        )

    net_cash_flow = (
        total_deposited
        -
        total_withdrawn
    )

    return {
        # Analysis 1
        "total_transactions":
            total_transactions,

        "deposits":
            deposits,

        "withdrawals":
            withdrawals,

        # Analysis 2
        "total_deposited":
            total_deposited,

        "total_withdrawn":
            total_withdrawn,

        "net_cash_flow":
            net_cash_flow,

        # Analysis 3
        "largest_transaction":
            largest_transaction,

        "average_transaction":
            average_transaction,

        "latest_transaction":
            latest_transaction,

        "latest_timestamp":
            latest_timestamp
    }

""" 
######### Learning Signature ######### 
Programmed by: Aperocho, Lance Gavriel
Date Submitted: December 17, 2026
 
Program Description: This program is a module meant to analyse any information that was logged in the transactions text file.
Reflection: I learned how to make use of try and except in various situations and scenarios and how to calculate and log the transaction information as well.

AI Usage
[ ] No AI Assistance – Completed independently without AI.
[/] AI as Support Tool – Used AI for explanations, syntax, or minor corrections.
[ ] AI as Collaborative Partner – Used AI to design, structure, or co-create significant code.
"""