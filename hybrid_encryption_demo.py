"""Local RSA-OAEP and Fernet round trip with ephemeral keys."""

import argparse
import base64
import json
import sys
from dataclasses import dataclass

from cryptography.fernet import Fernet
from Crypto.Cipher import PKCS1_OAEP
from Crypto.Hash import SHA256
from Crypto.PublicKey import RSA


@dataclass(frozen=True)
class Envelope:
    wrapped_key: bytes
    token: bytes

    def to_json(self):
        return json.dumps({
            "format": "rsa-oaep-sha256+fernet-v1",
            "wrapped_key": base64.b64encode(self.wrapped_key).decode("ascii"),
            "token": self.token.decode("ascii"),
        }, indent=2)


def encrypt(message: bytes, public_key: RSA.RsaKey) -> Envelope:
    key = Fernet.generate_key()
    token = Fernet(key).encrypt(message)
    wrapped = PKCS1_OAEP.new(public_key, hashAlgo=SHA256).encrypt(key)
    return Envelope(wrapped, token)


def decrypt(envelope: Envelope, private_key: RSA.RsaKey) -> bytes:
    key = PKCS1_OAEP.new(private_key, hashAlgo=SHA256).decrypt(envelope.wrapped_key)
    return Fernet(key).decrypt(envelope.token)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stdin", action="store_true", help="Read a complete message from stdin")
    parser.add_argument("--verify-only", action="store_true", help="Print only the verification result")
    args = parser.parse_args()
    try:
        text = sys.stdin.read() if args.stdin else input("Enter a message to encrypt: ")
    except EOFError:
        parser.error("No input received.")
    if not text:
        parser.error("Enter a nonempty message.")
    keys = RSA.generate(2048)
    data = text.encode("utf-8")
    envelope = encrypt(data, keys.public_key())
    recovered = decrypt(envelope, keys)
    if recovered != data:
        raise SystemExit("Round trip failed.")
    if not args.verify_only:
        print(envelope.to_json())
        print("Decrypted message:", recovered.decode("utf-8"))
    print("Round trip verified.")


if __name__ == "__main__":
    main()
