import string

def generate_key_matrix(key):
    key = key.upper().replace("J", "I")
    matrix = []
    used = set()

    for char in key:
        if char in string.ascii_uppercase and char not in used:
            used.add(char)
            matrix.append(char)

    for char in string.ascii_uppercase:
        if char not in used and char != "J":
            matrix.append(char)

    return [matrix[i:i+5] for i in range(0, 25, 5)]


def prepare_text(text):
    text = text.upper().replace("J", "I")
    result = ""
    i = 0
    while i < len(text):
        a = text[i]
        if i+1 < len(text):
            b = text[i+1]
            if a == b:
                result += a + "X"
                i += 1
            else:
                result += a + b
                i += 2
        else:
            result += a + "X"
            i += 1
    return result


def find_position(matrix, char):
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == char:
                return r, c


def playfair_encrypt(text, key):
    matrix = generate_key_matrix(key)
    text = prepare_text(text)
    cipher = ""

    for i in range(0, len(text), 2):
        r1, c1 = find_position(matrix, text[i])
        r2, c2 = find_position(matrix, text[i+1])

        if r1 == r2:
            cipher += matrix[r1][(c1+1)%5]
            cipher += matrix[r2][(c2+1)%5]
        elif c1 == c2:
            cipher += matrix[(r1+1)%5][c1]
            cipher += matrix[(r2+1)%5][c2]
        else:
            cipher += matrix[r1][c2]
            cipher += matrix[r2][c1]

    return cipher


def playfair_decrypt(text, key):
    matrix = generate_key_matrix(key)
    plain = ""

    for i in range(0, len(text), 2):
        r1, c1 = find_position(matrix, text[i])
        r2, c2 = find_position(matrix, text[i+1])

        if r1 == r2:
            plain += matrix[r1][(c1-1)%5]
            plain += matrix[r2][(c2-1)%5]
        elif c1 == c2:
            plain += matrix[(r1-1)%5][c1]
            plain += matrix[(r2-1)%5][c2]
        else:
            plain += matrix[r1][c2]
            plain += matrix[r2][c1]

    return plain

if __name__ == "__main__":
    print("===== Play Fair Cipher Tool =====")
    choice = input("Choose (E)ncrypt or (D)ecrypt: ").strip().upper()
    if choice not in ["E", "D"]:
        print("Invalid choice! Please enter E or D.")
        exit()
    text = input("Enter your message: ")
    try:
        key = input("Enter shift value string: ")
    except ValueError:
        print("Keys must be a string.")
        exit()
    if choice == "E":
        enc = playfair_encrypt(text, key)
        print("\nEncrypted Text:", enc)

    elif choice == "D":
        dec = playfair_decrypt(text, key)
        print("\nDecrypted Text:", dec)

    else:
        print("Invalid choice! Please enter E or D.")
