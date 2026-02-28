def caesar_encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            # Preserve case
            start = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - start + shift) % 26 + start)
        else:
            result += char  # Keep spaces and symbols unchanged

    return result


def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)


if __name__ == "__main__":
    print("===== Caeser Cipher Tool =====")
    choice = input("Choose (E)ncrypt or (D)ecrypt: ").strip().upper()
    if choice not in ["E", "D"]:
        print("Invalid choice! Please enter E or D.")
        exit()
    text = input("Enter your message: ")
    try:
        shift_value = int(input("Enter shift value (0-25): "))
    except ValueError:
        print("Keys must be integers! between 0 and 25.")
        exit()

    if choice == "E":
        encrypted = caesar_encrypt(text, shift_value)
        print("\nEncrypted Text:", encrypted)

    elif choice == "D":
        decrypted = caesar_decrypt(text, shift_value)
        print("\nDecrypted Text:", decrypted)

    else:
        print("Invalid choice! Please enter E or D.")