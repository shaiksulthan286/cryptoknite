from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad

# -------------------------------
# Function to adjust key length
# -------------------------------
def format_key(key):
    key_bytes = key.encode()

    # DES requires exactly 8 bytes
    if len(key_bytes) < 8:
        key_bytes = key_bytes.ljust(8, b'0')
    else:
        key_bytes = key_bytes[:8]

    return key_bytes


# -------------------------------
# Main Program
# -------------------------------
if __name__ == "__main__":
    print("===== 3DES Encryption Tool =====")
    choice = input("Choose (E)ncrypt or (D)ecrypt: ").strip().upper()

    if choice not in ["E", "D"]:
        print("Invalid choice!")
        exit()

    key1_input = input("Enter Key 1: ")
    key2_input = input("Enter Key 2: ")
    key3_input = input("Enter Key 3: ")

    key1 = format_key(key1_input)
    key2 = format_key(key2_input)
    key3 = format_key(key3_input)

    # -------------------------------
    # ENCRYPTION
    # -------------------------------
    if choice == "E":
        message = input("Enter message: ").encode()

        # Step 1: Encrypt with K1
        cipher1 = DES.new(key1, DES.MODE_CBC)
        step1 = cipher1.encrypt(pad(message, DES.block_size))

        # Step 2: Decrypt with K2
        cipher2 = DES.new(key2, DES.MODE_CBC, cipher1.iv)
        step2 = cipher2.decrypt(step1)

        # Step 3: Encrypt with K3
        cipher3 = DES.new(key3, DES.MODE_CBC, cipher1.iv)
        ciphertext = cipher3.encrypt(step2)

        print("\nCiphertext (hex):", ciphertext.hex())
        print("IV (hex):", cipher1.iv.hex())

    # -------------------------------
    # DECRYPTION
    # -------------------------------
    elif choice == "D":
        ciphertext_hex = input("Enter ciphertext (hex): ")
        iv_hex = input("Enter IV (hex): ")

        ciphertext = bytes.fromhex(ciphertext_hex)
        iv = bytes.fromhex(iv_hex)

        # Step 1: Decrypt with K3
        cipher3 = DES.new(key3, DES.MODE_CBC, iv)
        step2 = cipher3.decrypt(ciphertext)

        # Step 2: Encrypt with K2
        cipher2 = DES.new(key2, DES.MODE_CBC, iv)
        step1 = cipher2.encrypt(step2)

        # Step 3: Decrypt with K1
        cipher1 = DES.new(key1, DES.MODE_CBC, iv)
        decrypted = unpad(cipher1.decrypt(step1), DES.block_size)

        print("\nDecrypted:", decrypted.decode())