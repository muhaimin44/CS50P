from validator_collection import validators
import sys
msg = input("What's your email address?")
try:
    email_address = validators.email(msg, allow_empty = True)
except:
    print("Invalid")
    sys.exit()
print("Valid")
