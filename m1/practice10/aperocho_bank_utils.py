DAILY_WITHDRAW_LIMIT = 20000.0

def is_validamnt(amnt):
    return amnt > 0

def curr_format(amnt):
    return f"₱{amnt:,.2f}"

""" 
######### Learning Signature ######### 
Programmed by: Aperocho, Lance Gavriel
Date Submitted: December 17, 2026
 
Program Description: This program showcases an balance module that returns the balance to the caller.
Reflection: I learned how to make use of return, which will be necessary when modules load this file.

AI Usage
[/] No AI Assistance – Completed independently without AI.
[ ] AI as Support Tool – Used AI for explanations, syntax, or minor corrections.
[ ] AI as Collaborative Partner – Used AI to design, structure, or co-create significant code.
"""