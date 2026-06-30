from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding

# Load Public Key
with open("public_key.pem", "rb") as f:
    public_key = serialization.load_pem_public_key(
        f.read()
    )

# Baca pesan
with open("message.txt", "rb") as f:
    message = f.read()

# Baca signature
with open("signature.bin", "rb") as f:
    signature = f.read()

print("=== RECEIVER ===")
print("Pesan diterima:")
print(message.decode())

# Verifikasi
try:
    public_key.verify(
        signature,
        message,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )

    print("\n✅ SIGNATURE VALID")
    print("Dokumen asli dan tidak dimodifikasi")

except Exception:
    print("\n❌ SIGNATURE TIDAK VALID")
    print("Dokumen telah dimodifikasi")