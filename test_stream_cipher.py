# test_stream_cipher.py
import unittest
from stream_cipher import encrypt, decrypt, generate_keystream


class TestStreamCipher(unittest.TestCase):
    def test_roundtrip(self):
        key = "clave123"
        msg = "Prueba de cifrado"
        c = encrypt(msg, key)
        p = decrypt(c, key)
        self.assertEqual(p, msg)

    def test_different_keys_different_ciphertext(self):
        msg = "mismo mensaje"
        c1 = encrypt(msg, "k1")
        c2 = encrypt(msg, "k2")
        self.assertNotEqual(c1, c2)

    def test_determinism_same_key_same_ciphertext(self):
        msg = "hola"
        key = "misma"
        c1 = encrypt(msg, key)
        c2 = encrypt(msg, key)
        self.assertEqual(c1, c2)

    def test_various_lengths(self):
        key = "abc"
        for msg in ["a", "abc", "mensaje más largo 123", "unicode"]:
            c = encrypt(msg, key)
            self.assertEqual(decrypt(c, key), msg)

    def test_keystream_length(self):
        ks = generate_keystream("seed", 10)
        self.assertEqual(len(ks), 10)


if __name__ == "__main__":
    unittest.main()
