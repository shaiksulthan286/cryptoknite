pigpen_dict = {
    'A': '!', 'B': '@', 'C': '#',
    'D': '$', 'E': '%', 'F': '^',
    'G': '&', 'H': '*', 'I': '(',
    'J': ')', 'K': '-', 'L': '_',
    'M': '+', 'N': '=', 'O': '{',
    'P': '}', 'Q': '[', 'R': ']',
    'S': ':', 'T': ';', 'U': '<',
    'V': '>', 'W': '?', 'X': '/',
    'Y': '~', 'Z': '`'
}

reverse_pigpen = {v: k for k, v in pigpen_dict.items()}


def pigpen_encrypt(text):
    text = text.upper()
    result = ""

    for char in text:
        if char in pigpen_dict:
            result += pigpen_dict[char]
        else:
            result += char

    return result


def pigpen_decrypt(text):
    result = ""

    for char in text:
        if char in reverse_pigpen:
            result += reverse_pigpen[char]
        else:
            result += char

    return result

if __name__ == "__main__":
    print("===== Pigpen Cipher Tool =====")
    choice = input("Choose (E)ncrypt or (D)ecrypt: ").strip().upper()
    if choice not in ["E", "D"]:
        print("Invalid choice! Please enter E or D.")
        exit()
    text = input("Enter your message: ")

    if choice == "E":
        enc = pigpen_encrypt(text)
        print("\nEncrypted Text:", enc)

    elif choice == "D":
        dec = pigpen_decrypt(text)
        print("\nDecrypted Text:", dec)

    else:
        print("Invalid choice! Please enter E or D.")




