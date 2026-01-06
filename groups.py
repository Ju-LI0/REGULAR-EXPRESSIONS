import re

location = {"+1": "United States and Canada", "+62": "Indonesia", "+505": "Nicaragua",}

def main():
    pattern = r"(?P<contry_code>\+\d{1,3}) \d{3}-\d{3}-\d{4}"
    number = input("Phone Number: ").strip()

    match = re.search(pattern, number)
    if match:
        contry_code = match.group("contry_code")
        print(location [contry_code])
    else:
        print("Invalid")

main()