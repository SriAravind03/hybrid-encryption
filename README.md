# Hybrid Encryption Demo

A small Python demo of **hybrid encryption**: a fast symmetric cipher protects the message, and RSA protects the symmetric key.

## How it works

1. Generate a 2048-bit RSA key pair.
2. Generate a symmetric key (Fernet).
3. Encrypt the message with the Fernet key.
4. Wrap the Fernet key with RSA-OAEP using SHA-256.
5. Decrypt the Fernet key with the RSA private key.
6. Decrypt the message with the recovered Fernet key.

## Requirements

- Python 3.8+
- `cryptography`
- `pycryptodome`

```bash
pip install -r requirements.txt
```

## Usage

```bash
python hybrid_encryption_demo.py
```

Enter a sample message. The program prints the JSON envelope, recovered message and verification result. Use fictional input because the default mode prints the text.

For a multiline message without echoing the result, run `python hybrid_encryption_demo.py --stdin --verify-only < sample.txt` in a shell with input redirection. In PowerShell, use `Get-Content -Raw sample.txt | python hybrid_encryption_demo.py --stdin --verify-only`.

Importing the module exposes `encrypt` and `decrypt` without prompting or generating keys. Run `python -m unittest -v` to verify Unicode and binary round trips.

## Note

This is an educational demo. Keys are generated in memory on every run and are never saved.
