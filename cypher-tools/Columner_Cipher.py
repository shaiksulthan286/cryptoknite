import math

def get_key_order(key):
    # Assign numeric order to key letters
    key = key.upper()
    sorted_key = sorted(list(key))
    order = []

    for char in key:
        order.append(sorted_key.index(char))
        sorted_key[sorted_key.index(char)] = None  # handle duplicates

    return order


def columnar_encrypt(text, key):
    text = text.replace(" ", "").upper()
    cols = len(key)
    rows = math.ceil(len(text) / cols)

    # Padding with X
    padded_text = text.ljust(rows * cols, 'X')

    # Create matrix
    matrix = [list(padded_text[i:i+cols]) for i in range(0, len(padded_text), cols)]

    key_order = get_key_order(key)
    cipher = ""

    for num in sorted(range(len(key_order)), key=lambda x: key_order[x]):
        for row in matrix:
            cipher += row[num]

    return cipher


def columnar_decrypt(cipher, key):
    cols = len(key)
    rows = math.ceil(len(cipher) / cols)

    key_order = get_key_order(key)

    # Create empty matrix
    matrix = [['' for _ in range(cols)] for _ in range(rows)]

    index = 0
    for num in sorted(range(len(key_order)), key=lambda x: key_order[x]):
        for row in range(rows):
            matrix[row][num] = cipher[index]
            index += 1

    # Read row-wise
    plain = ""
    for row in matrix:
        plain += ''.join(row)

    return plain.rstrip('X')  # remove padding


if __name__ == "__main__":
    print("===== Play Fair Cipher Tool =====")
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
        enc = columnar_encrypt(text, key)
        print("\nEncrypted Text:", enc)

    elif choice == "D":
        dec = columnar_decrypt(text, key)
        print("\nDecrypted Text:", dec)

    else:
        print("Invalid choice! Please enter E or D.")

