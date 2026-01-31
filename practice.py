email = input("Your email address: ")
if "@" in email and "." in email and email.index('@') < email.rindex('.') and ' ' not in email:
    print('Valid email')
else:
    print('Invalid email')