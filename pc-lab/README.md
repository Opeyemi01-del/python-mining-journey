# pqc_scanner

A small crypto inventory tool. It finds cryptography that a large quantum computer
could break (RSA, elliptic curves, Diffie-Hellman) so you know what to migrate to
post-quantum algorithms. It also flags algorithms that are already weak today.

This is an early, learning-stage project. Treat its results as a starting list to
check by hand, not as a security audit.

## What it checks

- **Source code.** Python files are read with `ast`, so comments and imports are not
  reported. Other languages, including Solidity, are matched line by line with patterns.
- **Key and certificate files** (`.pem`, `.crt`, `.cer`, `.key`).
- **TLS endpoints.** Protocol version, cipher suite and certificate key.

## Install

Needs Python 3.9 or newer (tested on 3.14).

```bash
pip install cryptography
```

## Use

Run these from inside this folder.

```bash
# Scan a folder
python pqc_scanner.py code test_project

# Save a JSON report, including remediation advice
python pqc_scanner.py code test_project --json report.json

# Exit with code 1 if anything quantum-vulnerable is found (for CI)
python pqc_scanner.py code test_project --fail-on-vulnerable

# Inspect a TLS endpoint
python pqc_scanner.py tls github.com --port 443

# Export a CycloneDX 1.6 cryptography bill of materials (CBOM)
python pqc_scanner.py code test_project --cbom cbom.json
```

## Example output

Shortened output from scanning `test_project`:

```text
[quantum-vulnerable] RSA              test_project/app.py:5
    rsa_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
[quantum-vulnerable] ECDSA/ECDH       test_project/Vault.sol:4
    return ecrecover(h, v, r, s);

--- Summary ---
risk value:16
quantum-vulnerable   ECDSA/ECDH       2
    -> Replace ECDH with ML-KEM(hybrid X25519 ML-KEM768 while migrating) and ECDSA with ML-DSA.
```

The risk value adds up a score for each finding: 4 for broken today (including RSA
or DSA keys under 2048 bits), 3 for quantum-vulnerable, 2 for weak.

## Limitations

- In Python files only a fixed list of calls is detected. For example,
  `from hashlib import md5` followed by `md5(data)` is missed.
- Pattern matching in other languages can report false positives.
- Only the first certificate in a chain file is read, and password-protected keys
  are skipped.
- The TLS check cannot see which key-exchange group was negotiated.

## Tests

```bash
pip install pytest
python -m pytest
```

## Use it responsibly

Scan only code you own, code you have written permission to scan, or public
repositories within their licences. Do not probe other people's servers beyond a
normal TLS handshake without a signed scope.

## Roadmap

- Move detection patterns into a rules file
- Package it as a `pqc-scan` command
- Run it as a GitHub Action
- Check for hybrid key exchange (X25519MLKEM768) in TLS
