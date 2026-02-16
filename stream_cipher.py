# stream_cipher.py
from __future__ import annotations

import hashlib
import random
from typing import Union


def _seed_to_uint64(seed: str) -> int:
    """Convierte una clave (string) a un entero estable usando SHA-256."""
    digest = hashlib.sha256(seed.encode("utf-8")).digest()
    return int.from_bytes(digest[:8], byteorder="big", signed=False)


def generate_keystream(seed: str, length: int) -> bytes:
    """
    Genera un keystream pseudoaleatorio determinístico de 'length' bytes.
    Misma seed -> mismo keystream.
    """
    if length < 0:
        raise ValueError("length no puede ser negativo")

    prng = random.Random(_seed_to_uint64(seed))  # PRNG básico, determinístico
    return bytes(prng.getrandbits(8) for _ in range(length))

def xor_bytes(a: bytes, b: bytes) -> bytes:
    """XOR byte a byte (requiere misma longitud)."""
    if len(a) != len(b):
        raise ValueError("Para XOR, ambos inputs deben tener la misma longitud")
    return bytes(x ^ y for x, y in zip(a, b))


def encrypt(plaintext: Union[str, bytes], seed: str) -> bytes:
    """
    Cifra con XOR: C = P XOR KS
    Retorna ciphertext en bytes.
    """
    p = plaintext.encode("utf-8") if isinstance(plaintext, str) else plaintext
    ks = generate_keystream(seed, len(p))
    return xor_bytes(p, ks)

def decrypt(ciphertext: bytes, seed: str) -> str:
    """
    Descifra con XOR: P = C XOR KS
    Retorna plaintext como string (utf-8).
    """
    ks = generate_keystream(seed, len(ciphertext))
    p = xor_bytes(ciphertext, ks)
    return p.decode("utf-8")

def to_hex(b: bytes) -> str:
    return b.hex()


if __name__ == "__main__":
    key = "mi_clave_segura"
    msg = "Hola UVG"

    c = encrypt(msg, key)
    print("Plaintext:", msg)
    print("Cipher (hex):", to_hex(c))
    print("Decrypted:", decrypt(c, key))
