def vigenere_encrypt(text, key):
    text = text.upper()
    key = key.upper()
    cipher = ""
    key_index = 0

    for char in text:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')
            encrypted = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            cipher += encrypted
            key_index += 1
        else:
            cipher += char

    return cipher


def vigenere_decrypt(cipher, key):
    cipher = cipher.upper()
    key = key.upper()
    plain = ""
    key_index = 0

    for char in cipher:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')
            decrypted = chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
            plain += decrypted
            key_index += 1
        else:
            plain += char

    return plain


if __name__ == "__main__":
    print("===== Vigenère Cipher Cipher Tool =====")
    choice = input("Choose (E)ncrypt or (D)ecrypt: ").strip().upper()
    if choice not in ["E", "D"]:
        print("Invalid choice! Please enter E or D.")
        exit()
    text = input("Enter your message: ")
    try:
        key = input("Enter key string: ")
    except ValueError:
        print("Keys must be a string.")
        exit()
    if choice == "E":
        enc = vigenere_encrypt(text, key)
        print("\nEncrypted Text:", enc)

    elif choice == "D":
        dec = vigenere_decrypt(text, key)
        print("\nDecrypted Text:", dec)

    else:
        print("Invalid choice! Please enter E or D.")

