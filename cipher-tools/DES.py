from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad

# Key must be 8 bytes for DES
key = b"8bytekey"

cipher = DES.new(key, DES.MODE_CBC)

if __name__ == "__main__":
    print("===== Play Fair Cipher Tool =====")
    choice = input("Choose (E)ncrypt or (D)ecrypt: ").strip().upper()
    if choice not in ["E", "D"]:
        print("Invalid choice! Please enter E or D.")
        exit()
    text = input("Enter your message: ").strip()
    message = b"Hello Cyber Security"
    if choice == "E":
        ciphertext = cipher.encrypt(pad(message, DES.block_size))
        print("Encrypted:", ciphertext)

    elif choice == "D":
        decipher = DES.new(key, DES.MODE_CBC, cipher.iv)
        plaintext = unpad(decipher.decrypt(message), DES.block_size)

        print("Decrypted:", plaintext.decode())

    else:
        print("Invalid choice! Please enter E or D.")


