import struct
import math

# Left rotate function
def left_rotate(x, c):
    return ((x << c) | (x >> (32 - c))) & 0xFFFFFFFF

# MD5 main function
def md5(message):

    # Convert message to bytes
    message = bytearray(message.encode())

    original_bit_len = (8 * len(message)) & 0xffffffffffffffff

    # Append '1' bit
    message.append(0x80)

    # Pad with zeros until length ≡ 448 mod 512
    while (len(message) * 8) % 512 != 448:
        message.append(0)

    # Append original length
    message += struct.pack('<Q', original_bit_len)

    # Initialize variables
    A = 0x67452301
    B = 0xefcdab89
    C = 0x98badcfe
    D = 0x10325476

    # Per-round shift amounts
    s = [
        7,12,17,22, 7,12,17,22, 7,12,17,22, 7,12,17,22,
        5,9,14,20, 5,9,14,20, 5,9,14,20, 5,9,14,20,
        4,11,16,23, 4,11,16,23, 4,11,16,23, 4,11,16,23,
        6,10,15,21, 6,10,15,21, 6,10,15,21, 6,10,15,21
    ]

    # Constants
    K = [int(abs(math.sin(i + 1)) * (2**32)) & 0xFFFFFFFF for i in range(64)]

    # Process in 512-bit chunks
    for chunk_offset in range(0, len(message), 64):

        a, b, c, d = A, B, C, D

        chunk = message[chunk_offset:chunk_offset+64]
        M = struct.unpack('<16I', chunk)

        for i in range(64):

            if 0 <= i <= 15:
                f = (b & c) | (~b & d)
                g = i
            elif 16 <= i <= 31:
                f = (d & b) | (~d & c)
                g = (5*i + 1) % 16
            elif 32 <= i <= 47:
                f = b ^ c ^ d
                g = (3*i + 5) % 16
            else:
                f = c ^ (b | ~d)
                g = (7*i) % 16

            temp = d
            d = c
            c = b
            b = (b + left_rotate((a + f + K[i] + M[g]) & 0xFFFFFFFF, s[i])) & 0xFFFFFFFF
            a = temp

        A = (A + a) & 0xFFFFFFFF
        B = (B + b) & 0xFFFFFFFF
        C = (C + c) & 0xFFFFFFFF
        D = (D + d) & 0xFFFFFFFF

    return ''.join(format(x, '02x') for x in struct.pack('<4I', A, B, C, D))


# Main program
if __name__ == "__main__":
    text = input("Enter text to hash: ")
    hash_value = md5(text)
    print("MD5 Hash :", hash_value)