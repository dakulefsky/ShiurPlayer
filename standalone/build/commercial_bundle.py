"""Repack a signed launcher and bind candidate metadata to the final installer."""
import argparse
import hashlib
import json
from pathlib import Path
import runpy
import zipfile

ROOT = Path(__file__).resolve().parents[1]
VERSION = runpy.run_path(str(ROOT / "app/version.py"))["APP_VERSION"]
PORTABLE = ROOT / f"shiur-player-windows-x64-{VERSION}.zip"
SETUP = ROOT.parent / "downloads" / f"shiur-player-setup-{VERSION}.exe"


def repack():
    launcher = ROOT / "build/Shiur Player.exe"
    entry = "Shiur Player/Shiur Player.exe"
    candidate = PORTABLE.with_suffix(".signing.zip")
    try:
        with zipfile.ZipFile(PORTABLE) as source, zipfile.ZipFile(candidate, "w") as target:
            if source.namelist().count(entry) != 1:
                raise ValueError("Expected one portable launcher in the package.")
            for info in source.infolist():
                data = launcher.read_bytes() if info.filename == entry else source.read(info)
                target.writestr(info, data)
        with zipfile.ZipFile(candidate) as verified:
            if verified.testzip() is not None or verified.read(entry) != launcher.read_bytes():
                raise ValueError("Signed portable candidate did not pass archive verification.")
        candidate.replace(PORTABLE)
    finally:
        candidate.unlink(missing_ok=True)


def record_signed_setup():
    path = ROOT / "build/release-metadata.json"
    metadata = json.loads(path.read_text(encoding="utf-8"))
    if metadata["version"] != VERSION:
        raise ValueError("Candidate metadata has the wrong version.")
    with SETUP.open("rb") as stream:
        metadata["sha256"] = hashlib.file_digest(stream, "sha256").hexdigest()
    metadata["size"] = SETUP.stat().st_size
    path.write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    with PORTABLE.open("rb") as stream:
        portable_hash = hashlib.file_digest(stream, "sha256").hexdigest()
    with zipfile.ZipFile(PORTABLE) as archive:
        components = []
        for entry in archive.infolist():
            if not entry.is_dir():
                with archive.open(entry) as stream:
                    checksum = hashlib.file_digest(stream, "sha256").hexdigest()
                components.append({"path": entry.filename, "size": entry.file_size, "sha256": checksum})
    inventory = {
        "version": VERSION,
        "installer": {"name": SETUP.name, "sha256": metadata["sha256"]},
        "portable": {"name": PORTABLE.name, "sha256": portable_hash},
        "files": components,
    }
    (ROOT / "build/release-inventory.json").write_text(
        json.dumps(inventory, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("step", choices=["repack", "record-signed-setup"])
    if parser.parse_args().step == "repack":
        repack()
    else:
        record_signed_setup()
