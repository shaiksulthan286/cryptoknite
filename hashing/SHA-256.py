import hashlib


def sha256_hash(message):
    # Convert message to bytes
    message_bytes = message.encode('utf-8')

    # Create SHA-256 hash object
    hash_object = hashlib.sha256(message_bytes)

    # Get hexadecimal digest
    hash_hex = hash_object.hexdigest()

    return hash_hex


# Main Program
if __name__ == "__main__":
    text = input("Enter text to hash: ")

    result = sha256_hash(text)

    print("\nSHA-256 Hash:")
    print(result)