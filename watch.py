import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    # Match an iframe's src attribute pointing to a YouTube embed URL, capturing the video ID
    match = re.search(
        r'<iframe[^>]*?\ssrc="(?:https?://)?(?:www\.)?youtube\.com/embed/([^"?/]+)"',
        s
    )
    if match:
        return f"https://youtu.be/{match.group(1)}"
    return None


if __name__ == "__main__":
    main()
