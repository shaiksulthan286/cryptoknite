import math

def is_valid_key(a):
    return math.gcd(a, 26) == 1


def mod_inverse(a, m):
    try:
        return pow(a, -1, m)
    except ValueError:
        return None


def affine_encrypt(plain_text, a, b):
    if not is_valid_key(a):
        return "Invalid key! 'a' must be coprime with 26."

    result = ""

    for char in plain_text:
        if char.isalpha():
            is_upper = char.isupper()
            x = ord(char.upper()) - ord('A')
            encrypted = (a * x + b) % 26
            encrypted_char = chr(encrypted + ord('A'))
            result += encrypted_char if is_upper else encrypted_char.lower()
        else:
            result += char

    return result


def affine_decrypt(cipher_text, a, b):
    if not is_valid_key(a):
        return "Invalid key! 'a' must be coprime with 26."

    a_inv = mod_inverse(a, 26)
    if a_inv is None:
        return "Modular inverse does not exist."

    result = ""

    for char in cipher_text:
        if char.isalpha():
            is_upper = char.isupper()
            y = ord(char.upper()) - ord('A')
            decrypted = (a_inv * (y - b)) % 26
            decrypted_char = chr(decrypted + ord('A'))
            result += decrypted_char if is_upper else decrypted_char.lower()
        else:
            result += char

    return result


if __name__ == "__main__":
    print("===== Affine Cipher Tool =====")

    choice = input("Choose (E)ncrypt or (D)ecrypt: ").strip().upper()
    if choice not in ["E", "D"]:
        print("Invalid choice! Please enter E or D.")
        exit()
    text = input("Enter your message: ")

    try:
        a = int(input("Enter multiplicative key (a): "))
        b = int(input("Enter additive key (b): "))
    except ValueError:
        print("Keys must be integers!")
        exit()


    if choice == "E":
        result = affine_encrypt(text, a, b)
        print("\nEncrypted Text:", result)

    elif choice == "D":
        result = affine_decrypt(text, a, b)
        print("\nDecrypted Text:", result)

    else:
        print("Invalid choice! Please enter E or D.")