import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    # Exactly four groups of 1-3 digits separated by dots
    match = re.fullmatch(r"(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})", ip)
    if not match:
        return False

    for part in match.groups():
        # Reject leading zeros (e.g. "001"), but allow a lone "0"
        if len(part) > 1 and part.startswith("0"):
            return False
        # Each byte must be between 0 and 255
        if int(part) > 255:
            return False

    return True


if __name__ == "__main__":
    main()
