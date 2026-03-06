import math

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d
    return None

p = 3
q = 11

n = p * q
phi = (p - 1) * (q - 1)

e = 7
d = mod_inverse(e, phi)

def encrypt(msg):
    return [(ord(char) ** e) % n for char in msg]

def decrypt(cipher):
    return ''.join(chr((c ** d) % n) for c in cipher)

if __name__ == "__main__":

    print("===== RSA Cipher Tool =====")
    choice = input("Choose (E)ncrypt or (D)ecrypt: ").strip().upper()
    if choice not in ["E", "D"]:
        print("Invalid choice! Please enter E or D.")
        exit()
    text = input("Enter your message: ")

    if choice == "E":
        enc = encrypt(text)
        print("\nEncrypted Text:", enc)

    elif choice == "D":
        dec = decrypt(text)
        print("\nDecrypted Text:", dec)

    else:
        print("Invalid choice! Please enter E or D.")

print("Public Key:", (e, n))
print("Private Key:", (d, n))