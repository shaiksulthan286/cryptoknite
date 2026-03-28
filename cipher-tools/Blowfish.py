from Crypto.Cipher import Blowfish
from Crypto.Util.Padding import pad, unpad

# -------------------------------
# Format key (Blowfish supports 4–56 bytes)
# -------------------------------
def format_key(key):
    key_bytes = key.encode()

    if len(key_bytes) < 4:
        key_bytes = key_bytes.ljust(4, b'0')
    elif len(key_bytes) > 56:
        key_bytes = key_bytes[:56]

    return key_bytes


# -------------------------------
# Main Program
# -------------------------------
if __name__ == "__main__":
    print("===== Blowfish Encryption Tool =====")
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

        cipher = Blowfish.new(key, Blowfish.MODE_CBC)
        ciphertext = cipher.encrypt(pad(message, Blowfish.block_size))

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

        cipher = Blowfish.new(key, Blowfish.MODE_CBC, iv)
        decrypted = unpad(cipher.decrypt(ciphertext), Blowfish.block_size)

        print("\nDecrypted:", decrypted.decode())