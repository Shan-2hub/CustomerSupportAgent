from pathlib import Path
import base64
import binascii
import tarfile

BASE = Path(__file__).resolve().parent
PARTS = BASE / "bundle_parts"
ARCHIVE = BASE / "Topic8_Customer_Support_Agent_Source.tar.xz"

def main():
    paths = sorted(PARTS.glob("*.txt"))
    if len(paths) != 8:
        raise SystemExit(f"Expected 8 bundle parts, found {len(paths)}")
    encoded = "".join(p.read_text(encoding="ascii").strip() for p in paths)
    try:
        raw = base64.b64decode(encoded, validate=True)
    except binascii.Error as exc:
        raise SystemExit(f"Bundle base64 is invalid: {exc}")
    ARCHIVE.write_bytes(raw)
    with tarfile.open(ARCHIVE, "r:xz") as archive:
        archive.extractall(path=BASE)
    project = BASE / "Topic8_Customer_Support_Agent"
    if not (project / "agent_support.py").exists():
        raise SystemExit("Bundle extraction verification failed: agent_support.py missing")
    print(f"Extracted Topic 8 project ({len(paths)} parts, {len(raw)} bytes).")

if __name__ == "__main__":
    main()
