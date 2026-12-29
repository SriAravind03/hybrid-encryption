import json
import unittest
from hybrid_encryption_demo import RSA, decrypt, encrypt


class RoundTrip(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.keys = RSA.generate(2048)

    def test_round_trip(self):
        for data in (b"", "வணக்கம்".encode(), bytes(range(256)) * 20):
            encrypted = encrypt(data, self.keys.public_key())
            self.assertEqual(decrypt(encrypted, self.keys), data)

    def test_portable_fields(self):
        encrypted = encrypt(b"example", self.keys.public_key())
        self.assertEqual(set(json.loads(encrypted.to_json())), {"format","wrapped_key","token"})

    def test_fresh_envelopes(self):
        public = self.keys.public_key()
        self.assertNotEqual(encrypt(b"example", public), encrypt(b"example", public))
