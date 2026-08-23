import sys

class InvalidAgeException(Exception):
    pass

def register(age):
    if age < 25:
        raise InvalidAgeException("Age should be above 24")
    print("Registration successful")

try:
    register(18)
except InvalidAgeException as e:
    print(e)
    sys.exit()

