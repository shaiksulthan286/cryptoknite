from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

# AES key must be 16, 24, or 32 bytes
key = b"thisisasecretkey"

cipher = AES.new(key, AES.MODE_CBC)

message = b"Hello Cyber Security"

# Encrypt
ciphertext = cipher.encrypt(pad(message, AES.block_size))

print("Encrypted:", ciphertext)

# Decrypt
decipher = AES.new(key, AES.MODE_CBC, cipher.iv)
plaintext = unpad(decipher.decrypt(ciphertext), AES.block_size)

print("Decrypted:", plaintext.decode())