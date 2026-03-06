def rot13(text):
    result = ""

    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - start + 13) % 26 + start)
        else:
            result += char

    return result

if __name__ == "__main__":
    print("===== ROT13 Cipher Tool =====")
    choice = input("Choose (E)ncrypt or (D)ecrypt: ").strip().upper()
    if choice not in ["E", "D"]:
        print("Invalid choice! Please enter E or D.")
        exit()
    text = input("Enter your message: ")

    if choice == "E":
        enc = rot13(text)
        print("\nEncrypted Text:", enc)

    elif choice == "D":
        dec = rot13(text)
        print("\nDecrypted Text:", dec)

    else:
        print("Invalid choice! Please enter E or D.")



