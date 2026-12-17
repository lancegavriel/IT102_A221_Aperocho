import streamlit as st
import os
st.write(os.getcwd())

from aperocho_bank_account import (
    SavingsAcc,
    StudentAcc
)

import aperocho_bank_auth
import aperocho_bank_analysis
import aperocho_bank_storage
import aperocho_bank_transactions
import aperocho_bank_utils
import aperocho_bank_receipt

st.set_page_config(
    page_title="AperochoBank",
    page_icon="🤑",
    layout="wide"
)

st.markdown(
    """
    <style>
    [data-testid="stSidebar"] {
        background-color: #1c1c1c;
    }
    [data-testid="stSidebar"] * {
        color: #ececec !important;
    }
    [data-testid="stSidebar"] button,
    [data-testid="stSidebar"] button * {
        color: #000000 !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# session state

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "account" not in st.session_state:
    st.session_state.account = None

# header
st.markdown("# :violet[ AperochoBank - ATM ]")

st.caption(
    "A Digital Banking System"
)

# login and registration

if not st.session_state.logged_in:
    login_tab, reg_tab = st.tabs(
        [
            "Login",
            "Register"
        ]
    )

    # login tab
    with login_tab:
        st.subheader(
            "Welcome Back!"
        )
        account_num = st.text_input(
            "Account Number",
            key="login_account"
        )
        pin = st.text_input(
            "PIN",
            type="password",
            key="login_pin"
        )

        if st.button(
            "Login",
            width='stretch'
        ):

            account, message = (
                aperocho_bank_auth.login_acc(
                    account_num,
                    pin
                )
            )

            if account is not None:

                st.session_state.logged_in = True

                st.session_state.account = (
                    account
                )

                st.success(message)

                st.rerun()

            else:

                st.error(message)


    # registration

    with reg_tab:

        st.subheader(
            "Create Your AperochoBank Account"
        )

        name = st.text_input(
            "Full Name",
            key="register_name"
        )

        account_num = st.text_input(
            "Account Number",
            key="register_account"
        )

        pin = st.text_input(
            "Create 4-Digit PIN",
            type="password",
            key="register_pin"
        )

        confirm_pin = st.text_input(
            "Confirm PIN",
            type="password",
            key="register_confirm_pin"
        )

        account_type = st.selectbox(
            "Account Type",
            [
                "Savings Account",
                "Student Account"
            ]
        )

        starting_balance = st.number_input(
            "Starting Balance",
            min_value=0.0,
            step=100.0,
            format="%.2f"
        )

        if st.button(
            "Create Account",
            width='stretch'
        ):

            account, message = (
                aperocho_bank_auth
                .reg_acc(
                    name,
                    account_num,
                    pin,
                    confirm_pin,
                    account_type,
                    starting_balance
                )
            )

            if account is not None:

                st.success(message)

                st.info(
                    "Your account has been created. "
                    "Please use the Login tab."
                )

            else:

                st.error(message)


# banking app (logged in)

else:

    account = (
        st.session_state.account
    )


    # sidebar

    st.sidebar.title(
        "Aperocho Bank - ATM"
    )

    st.sidebar.write(
        f"**{account.account_name}**"
    )

    st.sidebar.caption(
        account.get_accounttype()
    )

    st.sidebar.write(
        f"Account: "
        f"{account.account_num}"
    )

    st.sidebar.divider()


    menu = st.sidebar.radio(
        "Banking Menu",
        [
            "Dashboard",
            "Deposit",
            "Withdraw",
            "Transaction History",
            "Transaction Analysis",
            "Change PIN"
        ]
    )


    st.sidebar.divider()


    if st.sidebar.button(
        "Logout",
        width='stretch'
    ):

        st.session_state.logged_in = False

        st.session_state.account = None

        st.rerun()


    # Dashboard

    if menu == "Dashboard":

        st.header(
            f"Welcome, {account.account_name}"
        )

        st.subheader(
            "Account Overview"
        )

        col1, col2, col3 = st.columns(3)


        col1.metric(
            "Current Balance",
            aperocho_bank_utils
            .curr_format(
                account.check_balance()
            )
        )
        col2.metric(
            "Account Type",
            account.get_accounttype()
        )
        col3.metric(
            "Account Number",
            account.account_num
        )
        st.divider()


        st.info(
            "Select a banking service from "
            "the menu on the left."
        )


    # Deposit
    elif menu == "Deposit":
        st.header(
            "Deposit Money"
        )
        st.write(
            f"Current Balance: "
            f"**{aperocho_bank_utils.curr_format(account.check_balance())}**"
        )
        amnt = st.number_input(
            "Deposit amount",
            min_value=0.0,
            step=100.0,
            format="%.2f"
        )

        if st.button(
            "Confirm Deposit",
            width='stretch'
        ):
            if not aperocho_bank_utils.is_validamnt(
                amnt
            ):
                st.error(
                    "Invalid deposit amount."
                )
            else:
                success = account.deposit(
                    amnt
                )
                if success:
                    aperocho_bank_storage.update_acc(
                        account
                    )
                    aperocho_bank_transactions.record_transactions(
                        account,
                        "Deposit",
                        amnt
                    )
                    st.success(
                        "Deposit successful."
                    )
                    st.metric(
                        "New Balance",
                        aperocho_bank_utils
                        .curr_format(
                            account.check_balance()
                        )
                    )
                    receipt_text, receipt_name = (
                        aperocho_bank_receipt.create_receipt(
                            account,
                            "Deposit",
                            amnt
                        )
                    )
                    st.download_button(
                        "Download E-Receipt",
                        data=receipt_text,
                        file_name=receipt_name,
                        mime="text/plain"
                    )
                    
    # Withdraw
    elif menu == "Withdraw":
        st.header(
            "Withdraw Money"
        )
        st.write(
            f"Available Balance: "
            f"**{aperocho_bank_utils.curr_format(account.check_balance())}**"
        )
        remaining = (
            aperocho_bank_utils.DAILY_WITHDRAW_LIMIT
            - aperocho_bank_transactions.get_withdrawn_today(
                account.account_num
            )
        )

        st.write(
            f"Daily Limit Remaining: "
            f"**{aperocho_bank_utils.curr_format(remaining)}**"
        )
        amnt = st.number_input(
            "Withdrawal amount",
            min_value=0.0,
            step=100.0,
            format="%.2f"
        )
        if st.button(
            "Confirm Withdrawal",
            width='stretch'
        ):
            if not aperocho_bank_utils.is_validamnt(
                amnt
            ):
                st.error(
                    "Invalid withdrawal amount."
                )
            elif amnt > account.check_balance():

                st.error(
                    "Insufficient balance."
                )
            elif amnt > remaining:
                st.error(
                    f"Daily withdrawal limit exceeded. "
                    f"You can still withdraw "
                    f"{aperocho_bank_utils.curr_format(remaining)} today."
                )
            else:
                success = account.withdraw(
                    amnt
                )

                if success:
                    aperocho_bank_storage.update_acc(
                        account
                    )

                    aperocho_bank_transactions.record_transactions(
                        account,
                        "Withdraw",
                        amnt
                    )

                    st.success(
                        "Withdrawal successful."
                    )

                    st.metric(
                        "New Balance",
                        aperocho_bank_utils
                        .curr_format(
                            account.check_balance()
                        )
                    )
                    receipt_text, receipt_name = (
                        aperocho_bank_receipt.create_receipt(
                            account,
                            "Withdraw",
                            amnt
                        )
                    )
                    st.download_button(
                        "Download E-Receipt",
                        data=receipt_text,
                        file_name=receipt_name,
                        mime="text/plain"
                    )


    # Transaction History

    elif menu == "Transaction History":
        st.header(
            "Transaction History"
        )
        transactions = (
            aperocho_bank_transactions
            .get_transactions()
        )

        transactions = [
            transaction
            for transaction in transactions
            if transaction.get(
                "account_num"
            ) == account.account_num
        ]

        if transactions:
            display_data = []
            for transaction in transactions:
                display_data.append({
                    "Timestamp":
                        transaction.get(
                            "timestamp",
                            "N/A"
                        ),

                    "Transaction":
                        transaction.get(
                            "transaction",
                            "N/A"
                        ),

                    "amnt":
                        aperocho_bank_utils
                        .curr_format(
                            transaction.get(
                                "amount",
                                0
                            )
                        ),

                    "Balance After":
                        aperocho_bank_utils
                        .curr_format(
                            transaction.get(
                                "balance_after",
                                0
                            )
                        )
                })


            st.dataframe(
                display_data,
                width='stretch',
                hide_index=True
            )

        else:

            st.info(
                "No transaction history available."
            )


    # Transaction Analysis

    elif menu == "Transaction Analysis":
        st.header(
            "Transaction Analysis"
        )
        result = (
            aperocho_bank_analysis
            .analyze_transcns(
                account.account_num
            )
        )


        # Anlys 1

        st.subheader(
            "1. Transaction Summary"
        )
        col1, col2, col3 = st.columns(3)
        col1.metric(
            "Total Transactions",
            result[
                "total_transactions"
            ]
        )
        col2.metric(
            "Deposits",
            result[
                "deposits"
            ]
        )
        col3.metric(
            "Withdrawals",
            result[
                "withdrawals"
            ]
        )
        st.divider()

        # Anlys 2
        st.subheader(
            "2. Money Flow Analysis"
        )
        col1, col2, col3 = st.columns(3)
        col1.metric(
            "Total Deposited",
            aperocho_bank_utils
            .curr_format(
                result[
                    "total_deposited"
                ]
            )
        )
        col2.metric(
            "Total Withdrawn",
            aperocho_bank_utils
            .curr_format(
                result[
                    "total_withdrawn"
                ]
            )
        )
        col3.metric(
            "Net Cash Flow",
            aperocho_bank_utils
            .curr_format(
                result[
                    "net_cash_flow"
                ]
            )
        )

        st.divider()

        # Analysis 3
        st.subheader(
            "3. Account Activity Analysis"
        )
        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Largest Transaction",
            aperocho_bank_utils
            .curr_format(
                result[
                    "largest_transaction"
                ]
            )
        )


        col2.metric(
            "Average Transaction",
            aperocho_bank_utils
            .curr_format(
                result[
                    "average_transaction"
                ]
            )
        )


        col3.metric(
            "Latest Transaction",
            result[
                "latest_transaction"
            ]
        )


        st.caption(
            f"Latest Activity: "
            f"{result['latest_timestamp']}"
        )

    # Change PIN
    elif menu == "Change PIN":
        st.header("Change PIN")

        old_pin = st.text_input(
            "Current PIN",
            type="password",
            key="old_pin"
        )
        new_pin = st.text_input(
            "New 4-Digit PIN",
            type="password",
            key="new_pin"
        )
        confirm_new_pin = st.text_input(
            "Confirm New PIN",
            type="password",
            key="confirm_new_pin"
        )

        if st.button(
            "Change PIN",
            width='stretch'
        ):
            success, message = aperocho_bank_auth.change_pin(
                account,
                old_pin,
                new_pin,
                confirm_new_pin
            )

            if success:
                st.success(message)
            else:
                st.error(message)