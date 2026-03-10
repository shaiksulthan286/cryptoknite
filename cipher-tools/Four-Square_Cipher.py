import string

alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"  # J removed


def generate_square(key):
    key = key.upper().replace("J", "I")
    seen = set()
    square = []

    for char in key + alphabet:
        if char not in seen and char in alphabet:
            seen.add(char)
            square.append(char)

    return [square[i:i + 5] for i in range(0, 25, 5)]


def find_position(square, char):
    for r in range(5):
        for c in range(5):
            if square[r][c] == char:
                return r, c


def encrypt(plaintext, key1, key2):
    plaintext = plaintext.upper().replace("J", "I").replace(" ", "")

    if len(plaintext) % 2 != 0:
        plaintext += "X"

    square1 = [list(alphabet[i:i + 5]) for i in range(0, 25, 5)]
    square4 = [list(alphabet[i:i + 5]) for i in range(0, 25, 5)]

    square2 = generate_square(key1)
    square3 = generate_square(key2)

    ciphertext = ""

    for i in range(0, len(plaintext), 2):
        a, b = plaintext[i], plaintext[i + 1]

        r1, c1 = find_position(square1, a)
        r2, c2 = find_position(square4, b)

        ciphertext += square2[r1][c2]
        ciphertext += square3[r2][c1]

    return ciphertext


def decrypt(ciphertext, key1, key2):
    square1 = [list(alphabet[i:i + 5]) for i in range(0, 25, 5)]
    square4 = [list(alphabet[i:i + 5]) for i in range(0, 25, 5)]

    square2 = generate_square(key1)
    square3 = generate_square(key2)

    plaintext = ""

    for i in range(0, len(ciphertext), 2):
        a, b = ciphertext[i], ciphertext[i + 1]

        r1, c1 = find_position(square2, a)
        r2, c2 = find_position(square3, b)

        plaintext += square1[r1][c2]
        plaintext += square4[r2][c1]

    return plaintext


if __name__ == "__main__":
    print("===== Four-Square Cipher Tool =====")
    choice = input("Choose (E)ncrypt or (D)ecrypt: ").strip().upper()
    if choice not in ["E", "D"]:
        print("Invalid choice! Please enter E or D.")
        exit()
    text = input("Enter your message: ")
    try:
        key1 = input("Enter key string: ")
    except ValueError:
        print("Keys must be a string.")
        exit()
    try:
        key2 = input("Enter key string: ")
    except ValueError:
        print("Keys must be a string.")
        exit()
    if choice == "E":
        enc = encrypt(text, key1, key2)
        print("\nEncrypted Text:", enc)

    elif choice == "D":
        dec = decrypt(text, key1, key2)
        print("\nDecrypted Text:", dec)

    else:
        print("Invalid choice! Please enter E or D.")

