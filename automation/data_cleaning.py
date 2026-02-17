#file handling automation logic 

from utils.validators import is_valid_name, is_valid_email, is_valid_age


def take_user_input():
    name = input("Enter Name: ")
    email = input("Enter Email: ")
    age = input("Enter Age: ")

    if not is_valid_name(name):
        print("❌ Invalid name (only letters, min 3 characters)")
        return None

    if not is_valid_email(email):
        print("❌ Invalid email format")
        return None

    if not is_valid_age(age):
        print("❌ Invalid age (must be 18 or above)")
        return None

    return {
        "name": name,
        "email": email,
        "age": age
    }
