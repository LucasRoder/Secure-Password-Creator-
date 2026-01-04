def generate_strong_password(length: int, number: bool, special_characters: bool):
    import random
    import string

    password = []
    if number == True and special_characters == True:
        password.append(random.choice("!" + "?" + "=" + "+" + "-" + "(" + ")" + "#"))
        password.append(random.choice(string.digits))
        password.append(random.choice(string.ascii_lowercase))
    elif special_characters == True:
        password.append(random.choice("!" + "?" + "=" + "+" + "-" + "(" + ")" + "#"))
        password.append(random.choice(string.ascii_lowercase))
    elif number == True:
        password.append(random.choice(string.digits))
        password.append(random.choice(string.ascii_lowercase))
    else:
        password.append(random.choice(string.ascii_lowercase))

    while len(password) < length:
        if number == True and special_characters == True:
            allowed_chars = string.digits + "!" + "?" + "=" + "+" + "-" + "(" + ")" + "#" + string.ascii_lowercase
            password.append(random.choice(allowed_chars))
        elif special_characters == True:
            allowed_chars = "!" + "?" + "=" + "+" + "-" + "(" + ")" + "#" + string.ascii_lowercase
            password.append(random.choice(allowed_chars))
        elif number == True:
            allowed_chars = string.digits + string.ascii_lowercase
            password.append(random.choice(allowed_chars))
        else:
            password.append(random.choice(string.ascii_lowercase))

    finalPassword = "".join(password)

    return finalPassword


if __name__ == "__main__":
    print("***************************")
    print("Welcome to Password Creator")
    print("***************************")
    print("")
    length = int(input("What would you like the length of your password to be?"))
    numbers_str = input("Type \"True\" for numbers, \"False\" for no numbers: ").strip().lower()
    special_characters_str = input("Type \"True\" for special characters, \"False\" for no special characters: ").strip().lower()

    if numbers_str == "true":
        numbers = True
    if numbers_str == "false":
        numbers = False
    if special_characters_str == "true":
        special_characters = True
    if special_characters_str == "false":
        special_characters = False

    print("Here is a list of possible passwords:")
    for i in range(10):
        print(generate_strong_password(length, numbers, special_characters))