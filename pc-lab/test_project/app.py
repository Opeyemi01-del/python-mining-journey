import hashlib
from cryptography.hazmat.primitives.asymmetric import rsa, ec, ed25519

# RSA key (quantum-vulnerable)
rsa_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)

# ECDSA key (quantum-vulnerable)
ec_key = ec.generate_private_key(ec.SECP256R1())

# Ed25519 key (quantum-vulnerable)
ed_key = ed25519.Ed25519PrivateKey.generate()

# Weak hashes
print(hashlib.md5(b"hello").hexdigest())
print(hashlib.sha1(b"hello").hexdigest())

# TODO: migrate to ML-KEM