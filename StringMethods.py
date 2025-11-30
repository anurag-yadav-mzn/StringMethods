username = input("Enter Name (in lowercase): ")
username_upper = username.upper()
print(f"Name in uppercase {username_upper}")
username_lower = username.lower()
print(f"Name in lowercase {username_lower}")
words = username_lower.split()
for word in words:
    print(f"\n Word in name:{word}")
