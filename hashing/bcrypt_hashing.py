import bcrypt

# -------------------------------
# Function to format password
# -------------------------------
def format_password(password):
    return password.encode()


# -------------------------------
# Main Program
# -------------------------------
if __name__ == "__main__":
    print("===== bcrypt Hashing Tool =====")
    choice = input("Choose (H)ash or (V)erify: ").strip().upper()

    if choice not in ["H", "V"]:
        print("Invalid choice!")
        exit()

    # -------------------------------
    # HASHING
    # -------------------------------
    if choice == "H":
        password = input("Enter password: ")
        password_bytes = format_password(password)

        # Generate salt and hash
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password_bytes, salt)

        print("\nHashed Password:", hashed.decode())

    # -------------------------------
    # VERIFICATION
    # -------------------------------
    elif choice == "V":
        password = input("Enter password: ")
        stored_hash = input("Enter stored hash: ")

        password_bytes = format_password(password)
        stored_hash_bytes = stored_hash.encode()

        # Verify password
        if bcrypt.checkpw(password_bytes, stored_hash_bytes):
            print("\nPassword is CORRECT ✅")
        else:
            print("\nPassword is INCORRECT ❌")