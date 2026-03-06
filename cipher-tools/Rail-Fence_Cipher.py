def rail_fence_encrypt(text, rails):
    fence = [[] for _ in range(rails)]
    rail = 0
    direction = 1

    for char in text:
        fence[rail].append(char)
        rail += direction

        if rail == 0 or rail == rails - 1:
            direction *= -1

    return ''.join(''.join(row) for row in fence)


def rail_fence_decrypt(cipher, rails):
    fence = [['\n' for _ in range(len(cipher))] for _ in range(rails)]
    rail = 0
    direction = 1

    # Mark positions
    for i in range(len(cipher)):
        fence[rail][i] = '*'
        rail += direction
        if rail == 0 or rail == rails - 1:
            direction *= -1

    # Fill characters
    index = 0
    for r in range(rails):
        for c in range(len(cipher)):
            if fence[r][c] == '*' and index < len(cipher):
                fence[r][c] = cipher[index]
                index += 1

    # Read zigzag
    result = []
    rail = 0
    direction = 1
    for i in range(len(cipher)):
        result.append(fence[rail][i])
        rail += direction
        if rail == 0 or rail == rails - 1:
            direction *= -1

    return ''.join(result)


if __name__ == "__main__":
    print("===== Rail Fence Cipher Tool =====")
    choice = input("Choose (E)ncrypt or (D)ecrypt: ").strip().upper()
    if choice not in ["E", "D"]:
        print("Invalid choice! Please enter E or D.")
        exit()
    text = input("Enter your message: ")
    try:
        rails = int(input("Enter shift value (0-25): "))
    except ValueError:
        print("Keys must be integers! between 0 and 25.")
        exit()

    if choice == "E":
        enc = rail_fence_encrypt(text, rails)
        print("\nEncrypted Text:", enc)

    elif choice == "D":
        dec = rail_fence_decrypt(text, rails)
        print("\nDecrypted Text:", dec)

    else:
        print("Invalid choice! Please enter E or D.")
