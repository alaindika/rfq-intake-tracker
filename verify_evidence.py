"""Check the published PDF evidence; this does not execute Power Automate."""

from pathlib import Path
import hashlib
import json
import sys


def verify(root: Path) -> int:
    records = json.loads((root / "file_integrity.json").read_text())
    if not records:
        raise ValueError("The evidence manifest is empty")
    saved_names = set()
    for record in records:
        name = record["saved_file"]
        source_name = record["source_file"]
        if Path(name).name != name or Path(source_name).name != source_name:
            raise ValueError("Manifest filenames must not contain directory paths")
        if name in saved_names:
            raise ValueError(f"Duplicate saved filename: {name}")
        saved_names.add(name)
        saved = (root / "." / name).read_bytes()
        source = (root / "." / source_name).read_bytes()
        digest = hashlib.sha256(saved).hexdigest()
        if saved != source or len(saved) != record["bytes"] or digest != record["sha256"]:
            raise ValueError(f"File evidence does not match the manifest/source: {name}")
        if record.get("matches_original") is not True:
            raise ValueError(f"Manifest does not record a successful comparison: {name}")
        print(f"PASS {name}: {len(saved)} bytes; SHA-256 {digest}")
    actual = {p.name for p in (root / ".").glob("*_RFQ-*.pdf")}
    if actual != saved_names:
        raise ValueError("Published saved PDFs and manifest entries differ")
    print(f"Verified {len(records)}/{len(records)} published PDF files. Live flow not executed.")
    return len(records)


if __name__ == "__main__":
    try:
        verify(Path(__file__).resolve().parent)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        sys.exit(1)
