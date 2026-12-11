import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    match = re.fullmatch(
        r"(\d{1,2})(?::(\d{2}))? (AM|PM) to (\d{1,2})(?::(\d{2}))? (AM|PM)", s
    )
    if not match:
        raise ValueError("invalid format")

    start = to_24_hour(match.group(1), match.group(2), match.group(3))
    end = to_24_hour(match.group(4), match.group(5), match.group(6))
    return f"{start} to {end}"


def to_24_hour(hour, minute, meridiem):
    hour = int(hour)
    minute = int(minute) if minute is not None else 0

    if not 1 <= hour <= 12 or not 0 <= minute <= 59:
        raise ValueError("invalid time")

    if meridiem == "PM":
        hour = hour % 12 + 12
    else:
        hour = hour % 12

    return f"{hour:02}:{minute:02}"


if __name__ == "__main__":
    main()
