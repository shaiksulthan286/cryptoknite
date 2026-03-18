from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

# -------------------------------
# Function to adjust key length
# -------------------------------
def format_key(key):
    key_bytes = key.encode()

    if len(key_bytes) < 16:
        key_bytes = key_bytes.ljust(16, b'0')
    elif len(key_bytes) < 24:
        key_bytes = key_bytes.ljust(24, b'0')
    elif len(key_bytes) < 32:
        key_bytes = key_bytes.ljust(32, b'0')
    else:
        key_bytes = key_bytes[:32]

    return key_bytes


# -------------------------------
# Main Program
# -------------------------------
if __name__ == "__main__":
    print("===== AES Encryption Tool =====")
    choice = input("Choose (E)ncrypt or (D)ecrypt: ").strip().upper()

    if choice not in ["E", "D"]:
        print("Invalid choice!")
        exit()

    key_input = input("Enter key: ")
    key = format_key(key_input)

    # -------------------------------
    # ENCRYPTION
    # -------------------------------
    if choice == "E":
        message = input("Enter message: ").encode()

        cipher = AES.new(key, AES.MODE_CBC)
        ciphertext = cipher.encrypt(pad(message, AES.block_size))

        print("\nCiphertext (hex):", ciphertext.hex())
        print("IV (hex):", cipher.iv.hex())

    # -------------------------------
    # DECRYPTION
    # -------------------------------
    elif choice == "D":
        ciphertext_hex = input("Enter ciphertext (hex): ")
        iv_hex = input("Enter IV (hex): ")

        ciphertext = bytes.fromhex(ciphertext_hex)
        iv = bytes.fromhex(iv_hex)

        cipher = AES.new(key, AES.MODE_CBC, iv)
        decrypted = unpad(cipher.decrypt(ciphertext), AES.block_size)

        print("\nDecrypted:", decrypted.decode())