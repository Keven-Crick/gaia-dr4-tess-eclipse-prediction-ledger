#!/usr/bin/env python3
"""Offline stdlib verifier for the frozen 2027-2029 Gaia DR4 / TESS eclipse prediction ledger bundle."""
import hashlib, json, pathlib, sys, tarfile

REPRO = pathlib.Path(__file__).resolve().parent

def sha256_file(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def main() -> int:
    sums = REPRO / "SHA256SUMS"
    checked = 0
    for ln in sums.read_text(encoding="utf-8").splitlines():
        if not ln.strip():
            continue
        digest, name = ln.split(None, 1)
        target = REPRO / name.lstrip("./")
        assert target.is_file(), f"Missing {name}"
        assert sha256_file(target) == digest, f"SHA-256 mismatch: {name}"
        checked += 1
    ledger = json.loads((REPRO / "OBSERVATORY_LEDGER_2027_2029.json").read_text(encoding="utf-8"))
    stars = ledger.get("stars") or ledger.get("candidates") or []
    assert len(stars) == 18, f"Expected 18 frozen stars, got {len(stars)}"
    rules = json.loads((REPRO / "IMAGE_RULES.json").read_text(encoding="utf-8"))
    assert rules, "Empty IMAGE_RULES.json"
    with tarfile.open(REPRO / "observatory-cert-lean-src.tar", "r") as tf:
        lean_members = [m.name for m in tf.getmembers() if m.name.endswith(".lean")]
        assert len(lean_members) >= 10, f"Unexpected Lean archive contents: {len(lean_members)}"
    print(f"PASS verify_all (gaia-dr4-tess-eclipse-prediction-ledger): {checked} repro files verified, 18 frozen stars, {len(lean_members)} Lean files archived.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
