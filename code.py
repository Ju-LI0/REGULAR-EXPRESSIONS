import re


def main():
    code = input("Hexadecimal color code: ")
    pattern = r"^#([a-fA-F0-9]){6}$"
    match = re.search(pattern, code, re.IGNORECASE)
    if match:   
        print("Valid. Matched with", match.group())
    else:
        print("Invalid.")

main()