import hashlib

def num_hash(data, algo):
    h = hashlib.new(algo, data.encode()).hexdigest()
    digits = "".join([c for c in h if c.isdigit()])
    return digits[:3].ljust(3, "0")

def rsa_encrypt(num_str, key):
    return str((int(num_str) ** key) % 997)

def build_blockchain(b1, b2, b3):
    h1 = num_hash(b1, "md5")
    h2 = num_hash(b2, "sha1")
    h3 = num_hash(b3, "sha256")
    combined = h1 + h2 + h3
    half = len(combined) // 2
    enc1 = rsa_encrypt(combined[:half], 3)
    enc2 = rsa_encrypt(combined[half:], 5)
    rev = (enc1 + enc2)[::-1]
    parts = [rev[i:i+len(rev)//4] for i in range(0, len(rev), len(rev)//4)]
    ph1 = num_hash(parts[1], "md5")
    ph2 = num_hash(parts[3], "sha1")
    ph3 = num_hash(parts[0], "sha256")
    ph4 = num_hash(parts[2], "md5")
    return ph1 + ph4 + ph2 + ph3

def compare_bc(bc1, bc2):
    line = ""
    for a, b in zip(bc1, bc2):
        line += "|" if a == b else "X"
    return line

b1 = input("Enter first block: ")
b2 = input("Enter second block: ")
b3 = input("Enter third block: ")
bc1 = build_blockchain(b1, b2, b3)

b1c = input("Enter first block (changed): ")
b2c = input("Enter second block (changed): ")
b3c = input("Enter third block (changed): ")
bc2 = build_blockchain(b1c, b2c, b3c)

print("Blockchain 1:", bc1)
print("Blockchain 2:", bc2)
print(compare_bc(bc1, bc2))
