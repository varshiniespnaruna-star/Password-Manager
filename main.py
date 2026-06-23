import base64

# Save password
def save_password():
    website = input("Enter Website Name: ")
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    encrypted_password = base64.b64encode(password.encode()).decode()

    with open("passwords.txt", "a") as file:
        file.write(f"{website},{username},{encrypted_password}\n")

    print("Password Saved Successfully!")

# View passwords
def view_passwords():
    try:
        with open("passwords.txt", "r") as file:
            data = file.readlines()

            if not data:
                print("No Passwords Saved.")
                return

            print("\nSaved Passwords:")
            for line in data:
                website, username, encrypted_password = line.strip().split(",")

                decrypted_password = base64.b64decode(
                    encrypted_password.encode()
                ).decode()

                print(f"Website: {website}")
                print(f"Username: {username}")
                print(f"Password: {decrypted_password}")
                print("-" * 30)

    except FileNotFoundError:
        print("No Password File Found.")

# Main Menu
while True:
    print("\n===== PASSWORD MANAGER =====")
    print("1. Save Password")
    print("2. View Passwords")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        save_password()

    elif choice == "2":
        view_passwords()

    elif choice == "3":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")