import random

# Step 1: Publicly shared prime number (p) and generator (g)
p = 23   # Prime number
g = 5    # Primitive root modulo 23

print("Public values:")
print("Prime (p):", p)
print("Generator (g):", g)

# Step 2: A chooses private key
A_private = random.randint(1, p-1)
A_public = pow(g, A_private, p)

# Step 3: B chooses private key
B_private = random.randint(1, p-1)
B_public = pow(g, B_private, p)

print("\n A Public Key:", A_public)
print("B Public Key:", B_public)

# Step 4: Exchange public keys and generate shared secret
A_shared_secret = pow(B_public, A_private, p)
B_shared_secret = pow(A_public, B_private, p)

print("\na Shared Secret:", A_shared_secret)
print("B Shared Secret:", B_shared_secret)

if A_shared_secret == B_shared_secret:
    print("\nKey Exchange Successful! Shared Secret Established.")
else:
    print("\nKey Exchange Failed!")