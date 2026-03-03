def generate_baconian_dict():
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    baconian_dict = {}

    for i, letter in enumerate(alphabet):
        binary = format(i, '05b')  # 5-bit binary
        code = binary.replace('0', 'A').replace('1', 'B')
        baconian_dict[letter] = code

    return baconian_dict


def baconian_encrypt(text):
    text = text.upper()
    baconian_dict = generate_baconian_dict()
    cipher = ""

    for char in text:
        if char.isalpha():
            cipher += baconian_dict[char] + " "
        else:
            cipher += char

    return cipher.strip()


def baconian_decrypt(cipher):
    baconian_dict = generate_baconian_dict()
    reverse_dict = {v: k for k, v in baconian_dict.items()}

    words = cipher.split()
    plain = ""

    for word in words:
        if word in reverse_dict:
            plain += reverse_dict[word]
        else:
            plain += "?"

    return plain


if __name__ == "__main__":
    print("===== Baconian Cipher Tool =====")
    choice = input("Choose (E)ncrypt or (D)ecrypt: ").strip().upper()
    if choice not in ["E", "D"]:
        print("Invalid choice! Please enter E or D.")
        exit()
    text = input("Enter your message: ")

    if choice == "E":
        enc = baconian_encrypt(text)
        print("\nEncrypted Text:", enc)

    elif choice == "D":
        dec = baconian_decrypt(text)
        print("\nDecrypted Text:", dec)

    else:
        print("Invalid choice! Please enter E or D.")


