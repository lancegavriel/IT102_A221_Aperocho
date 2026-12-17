def view_history():
    try:
        with open("transactions.txt", "r") as file:
            lines = file.readlines()
        return lines
    except FileNotFoundError:
        return []
            
""" 
######### Learning Signature ######### 
Programmed by: Aperocho, Lance Gavriel
Date Submitted: December 16, 2026
 
Program Description: This program showcases a view history module which basically reads the transactions text file and provides the data back to the caller.
Reflection: I learned how to make use of try and except, as a way to deal with potential errors.

AI Usage
[/] No AI Assistance – Completed independently without AI.
[ ] AI as Support Tool – Used AI for explanations, syntax, or minor corrections.
[ ] AI as Collaborative Partner – Used AI to design, structure, or co-create significant code.
"""