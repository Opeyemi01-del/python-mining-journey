# PQC Scanner: learning and visibility roadmap

Goal: build a trustworthy open-source quantum-vulnerability scanner, learn the
PQC field properly, and become a visible, recommendable practitioner on GitHub.
Rule: Kenny writes the code first, Claude reviews and explains.

## Safety rules (always)
- Scan only code you own, code you have written permission for, or public repos
  (respect licences). No probing of other people's servers beyond a normal TLS
  handshake without a signed scope.
- Publish aggregate findings, never name-and-shame individual projects.

## Phase 1: Solid core (weeks 1-2)
Code:
- [x] Finding dataclass, severity, --json, --fail-on-vulnerable
- [ ] REMEDIATION dict + remediation in report/JSON
- [ ] Web3 patterns: secp256k1, ecrecover, ECDSA.recover; add .sol to EXTENSIONS
- [ ] Tests with pytest (one test per pattern, one for exit code, one for JSON)
- [ ] Clean indentation / formatting (VS Code: 4 spaces, Format Document)
Learn:
- Shor vs Grover (what breaks, what only weakens)
- Harvest-now-decrypt-later; why signatures and key exchange differ in urgency

## Phase 2: Accuracy (weeks 3-4)
Code:
- [ ] ast-based Python detection (calls, key sizes), kill import/comment false positives
- [ ] Per-language rules file (patterns out of the .py, into JSON/YAML)
- [ ] Scan key/cert files (.pem, .crt) with the cryptography package
Learn:
- NIST FIPS 203 (ML-KEM), 204 (ML-DSA), 205 (SLH-DSA); FN-DSA draft
- NIST IR 8547 migration timeline (verify current status on nist.gov)

## Phase 3: Product shape (weeks 5-6)
Code:
- [ ] CycloneDX 1.6 CBOM export (--cbom FILE)
- [ ] Packaging: pyproject.toml, `pqc-scan` command
- [ ] GitHub Action wrapper + CI badge for the repo's own tests
- [ ] Better TLS check: openssl s_client -groups X25519MLKEM768 via subprocess
Learn:
- Crypto-agility, hybrid key exchange, what CBOM is and who asks for it

## Phase 4: Visibility (weeks 7-8, and ongoing)
- [ ] README: problem, install, one example output, safety note, roadmap
- [ ] License file, CONTRIBUTING.md, issue templates, tagged releases
- [ ] Write-up 1: "Quantum-vulnerable crypto in Ethereum tooling" (aggregate stats)
- [ ] Write-up 2: "How to build a crypto inventory scanner in Python"
- [ ] Open PRs/issues on related open-source PQC projects (liboqs, pqcrypto, etc.)
- [ ] Pin the repo on the GitHub profile; keep commits regular and meaningful

## Phase 5: Getting paid (after Phase 3 works)
- [ ] One-page "Quantum Readiness Assessment" offer (scope, deliverables, price)
- [ ] Sample report generated from a public project
- [ ] Pilot with 1-3 friendly local fintech/web3 contacts (with signed scope)
- [ ] Decide: stay services-first, or add hosted dashboard/API

## Mining Python track
Continue alongside, 1-2 sessions a week (python.MD plan).
