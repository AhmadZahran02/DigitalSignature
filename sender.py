from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding

# Pesan yang akan dikirim
message = b"Transfer Rp10.000.000"

# Load Private Key
with open("private_key.pem", "rb") as f:
    private_key = serialization.load_pem_private_key(
        f.read(),
        password=None
    )

# Membuat Signature
signature = private_key.sign(
    message,
    padding.PSS(
        mgf=padding.MGF1(hashes.SHA256()),
        salt_length=padding.PSS.MAX_LENGTH
    ),
    hashes.SHA256()
)

# Simpan pesan
with open("message.txt", "wb") as f:
    f.write(message)

# Simpan signature
with open("signature.bin", "wb") as f:
    f.write(signature)

print("=== SENDER ===")
print("Pesan:")
print(message.decode())

print("\n✅ Signature berhasil dibuat")
print("message.txt")
print("signature.bin")