firstname = input("What's your First Name: ").upper()
lastname = input("What's your Last Name: ").upper()
print("=" * 30)
print(f"{firstname} {lastname} Welcome to the Order processing Terminal of MAXICRUISE STORE ")
print("=" * 30)

lastnameslice = lastname[0:3].upper()
lastnnamelen = len(lastname)
print(f"Customer code: {lastnameslice}{lastnnamelen}")

while True:
    command = input("item prices: ")
    print("ECHO", command)
    if command.lower() == "quit":
        break
