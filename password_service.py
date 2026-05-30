import random
import string
import json
import os

from strength_checker import check_strength

PASSWORD_FILE = "passwords.json"

def create_password(length, upper, lower, digits, symbols, exclude):

    characters = ""

    if upper:
        characters += string.ascii_uppercase

    if lower:
        characters += string.ascii_lowercase

    if digits:
        characters += string.digits

    if symbols:
        characters += string.punctuation

    for char in exclude:
        characters = characters.replace(char, "")

    password = ''.join(random.choice(characters) for _ in range(length))

    strength = check_strength(password)

    save_password(password)

    return password, strength

def save_password(password):

    passwords = []

    if os.path.exists(PASSWORD_FILE):

        with open(PASSWORD_FILE, "r") as file:

            try:
                passwords = json.load(file)

            except:
                passwords = []

    passwords.append(password)

    with open(PASSWORD_FILE, "w") as file:

        json.dump(passwords, file, indent=4)

def fetch_history():

    if os.path.exists(PASSWORD_FILE):

        with open(PASSWORD_FILE, "r") as file:

            try:
                return json.load(file)

            except:
                return []

    return []