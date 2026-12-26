import re
import pytest
from pqc_scanner import QUANTUM_VULNERABLE, scan_code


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