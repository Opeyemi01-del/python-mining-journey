import re
import json
import pytest
import ast
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from pqc_scanner import (
    QUANTUM_VULNERABLE,
    CLASSICALLY_WEAK,
    find_python_calls,
    get_key_size,
    describe_pem,
    Finding,
    to_cbom,
    scan_code,
)



def test_scan_flags_key_file(tmp_path):
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    pem = key.public_key().public_bytes(
        serialization.Encoding.PEM,
        serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    (tmp_path / "server.pem").write_bytes(pem)

    with pytest.raises(SystemExit):
        scan_code(tmp_path, fail_on_vulnerable=True)


def test_cbom_groups_by_algorithm():
    findings = [
        Finding("quantum-vulnerable", "RSA", "a.py", 1, "x"),
        Finding("quantum-vulnerable", "RSA", "b.py", 7, "y"),
    ]
    cbom = to_cbom(findings)
    assert len(cbom["components"]) == 1
    assert len(cbom["components"][0]["evidence"]["occurrences"]) == 2


def test_pem_public_key_is_described():
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    pem = key.public_key().public_bytes(
        serialization.Encoding.PEM,
        serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    assert describe_pem(pem) == ("RSA-2048", True)

def test_ecrecover_is_flagged():
    line = "return ecrecover(h, v, r, s);"
    assert re.search(QUANTUM_VULNERABLE["ECDSA/ECDH"], line, re.I)
    
    
def test_secp256k1_is_flagged():
    line = 'const ec = new EC("secp256k1");'
    assert re.search(QUANTUM_VULNERABLE["ECDSA/ECDH"], line, re.I)
    


def test_secp256r1_is_flagged():
    line = 'curve = "secp256r1"'
    assert re.search(QUANTUM_VULNERABLE["ECDSA/ECDH"], line, re.I)


def test_fail_on_vulnerable_exits_1(tmp_path):
    (tmp_path / "Vault.sol").write_text("return ecrecover(h, v, r, s);")

    with pytest.raises(SystemExit) as error:
        scan_code(tmp_path, fail_on_vulnerable=True)

    assert error.value.code == 1
    

def test_json_report_has_remediation(tmp_path):
    (tmp_path / "Vault.sol").write_text("return ecrecover(h, v, r, s);")
    report_file = tmp_path / "report.json"

    scan_code(tmp_path, json_file=report_file)

    report = json.loads(report_file.read_text())
    assert "ML-DSA" in report["findings"][0]["remediation"]
    


def test_rsa_is_flagged():
    line = "key = rsa.generate_private_key(public_exponent=65537, key_size=2048)"
    assert re.search(QUANTUM_VULNERABLE["RSA"], line, re.I)
    

def test_dsa_is_flagged():
    line = "key = dsa.generate_private_key(public_exponent=65537, key_size=2048)"
    assert re.search(QUANTUM_VULNERABLE["DSA"], line, re.I)
    

@pytest.mark.parametrize(
    "name, line",
    [
        ("Diffie-Hellman", "dh.generate_parameters(generator=2, key_size=2048)"),
        ("Ed25519/X25519", "ed25519.Ed25519PrivateKey.generate()"),
        ("MD5", "hashlib.md5(data)"),
        ("SHA-1", "hashlib.sha1(data)"),
        ("DES/3DES", 'Cipher.getInstance("DES/ECB/PKCS5Padding")'),
        ("RC4", "cipher = ARC4.new(key)"),
    ],
)

def test_pattern_is_flagged(name, line):
    patterns = {**QUANTUM_VULNERABLE, **CLASSICALLY_WEAK}
    assert re.search(patterns[name], line, re.I)
    
    
def test_ast_ignores_imports():
    source = "from x import rsa\nkey = rsa.generate_private_key()"
    assert find_python_calls(source) == [(2, "RSA")]
    
    
def test_key_size_is_read():
    node = ast.parse("rsa.generate_private_key(key_size=2048)").body[0].value
    assert get_key_size(node) == 2048


def test_key_size_variable_is_none():
    node = ast.parse("rsa.generate_private_key(key_size=SIZE)").body[0].value
    assert get_key_size(node) is None
    


def test_small_rsa_key_is_flagged():
    source = "rsa.generate_private_key(key_size=1024)"
    assert (1, "Small key") in find_python_calls(source)