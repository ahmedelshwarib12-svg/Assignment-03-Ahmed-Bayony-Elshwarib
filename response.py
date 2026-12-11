from validator_collection import validators


def main():
    email = input("What's your email address? ")
    try:
        validators.email(email)
        print("Valid")
    except ValueError:
        print("Invalid")


main()
