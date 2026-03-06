def atbash_cipher(text):
    result = ""

    for char in text:
        if char.isalpha():
            if char.isupper():
                result += chr(ord('Z') - (ord(char) - ord('A')))
            else:
                result += chr(ord('z') - (ord(char) - ord('a')))
        else:
            result += char  # Keep spaces and symbols unchanged

    return result


if __name__ == "__main__":
    print("===== Atbash Cipher Tool =====")
    choice = input("Choose (E)ncrypt or (D)ecrypt: ").strip().upper()
    if choice not in ["E", "D"]:
        print("Invalid choice! Please enter E or D.")
        exit()

    text = input("Enter your message: ")

    if choice == "E":
        encrypted = atbash_cipher(text)
        print("\nEncrypted Text:", encrypted)

    elif choice == "D":
        decrypted = atbash_cipher(text)
        print("\nDecrypted Text:", decrypted)

    else:
        print("Invalid choice! Please enter E or D.")
