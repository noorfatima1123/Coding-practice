"""
Write a program that prompts the user for their first name, 
strips any extra whitespace, capitalizes it properly, and uses an 
f-string to print a polished welcome banner.
"""
name=input("What is your first name? ").strip().title()
print(f"Welcome! {name}")
