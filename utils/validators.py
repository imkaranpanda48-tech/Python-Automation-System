#exception handling 

def is_valid_name(name):
    return name.isalpha() and len(name) >= 3

def is_valid_email(email):
    return "@" in email and "." in email


def is_valid_age(age):
    try:
        age = int(age)
        return age >= 18
    except ValueError:
        return False
