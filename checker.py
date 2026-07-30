import re

password = input("Enter password: ")

if len(password) < 8:
    print("Weak")
elif not re.search("[0-9]", password):
    print("Weak")
elif not re.search("[A-Z]", password):
    print("Weak")
elif not re.search("[^a-zA-Z0-9]", password):
    print("Weak")
else:
    print("Strong")