from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.backends import default_backend
import os

print("=" * 60)
print("🔧 Fixing Certificate Files")
print("=" * 60)

# Create certs directory if it doesn't exist
os.makedirs('certs', exist_ok=True)

# Generate a new private key for the bank
print("\n1. Generating Bank's Private Key...")
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048,
    backend=default_backend()
)

# Save the private key
private_pem = private_key.private_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PrivateFormat.PKCS8,
    encryption_algorithm=serialization.NoEncryption()
)

with open("certs/bank.key.pem", "wb") as f:
    f.write(private_pem)
print("   ✓ Saved: certs/bank.key.pem")

# Generate the public key from the private key
print("\n2. Generating Bank's Public Key...")
public_key = private_key.public_key()

# Save the public key
public_pem = public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)

with open("certs/bank_pub.pem", "wb") as f:
    f.write(public_pem)
print("   ✓ Saved: certs/bank_pub.pem")

# Verify the files
print("\n3. Verifying Certificate Files...")
try:
    # Test reading private key
    with open("certs/bank.key.pem", "rb") as f:
        test_private = serialization.load_pem_private_key(
            f.read(),
            password=None,
            backend=default_backend()
        )
    print("   ✓ Private key is valid")
    
    # Test reading public key
    with open("certs/bank_pub.pem", "rb") as f:
        test_public = serialization.load_pem_public_key(
            f.read(),
            backend=default_backend()
        )
    print("   ✓ Public key is valid")
    
    print("\n" + "=" * 60)
    print("✅ SUCCESS! Certificates have been regenerated.")
    print("=" * 60)
    print("\n📋 Next Steps:")
    print("   1. Stop both servers (Ctrl+C)")
    print("   2. Restart bank.py")
    print("   3. Restart merchant.py")
    print("   4. Try the payment again in browser")
    print("\n")
    
except Exception as e:
    print(f"   ❌ ERROR: {e}")
    print("\n⚠️  Please check the certs folder and try again.")