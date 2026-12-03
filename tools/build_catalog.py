#!/usr/bin/env python3
"""Build catalog.json, the list of keyboards KeyMagic can install, from catalog.yml.

Each keyboard's name, description, font and icon are read from its .km2 file.
Download links are pinned to a commit, so the app installs exactly the file
whose sha256 the catalog lists.

    python3 tools/build_catalog.py                 # links pinned to HEAD
    python3 tools/build_catalog.py --commit <sha>  # links pinned to <sha>
"""
import argparse
import base64
import hashlib
import json
import os
import re
import struct
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

import yaml

ROOT = Path(__file__).resolve().parent.parent
REPO = os.environ.get("GITHUB_REPOSITORY", "thantthet/keymagic-keyboards")
MAX_INFO_BYTES = 0xFFFF  # KM2 info entries have a 16-bit length


class Km2Error(Exception):
    pass


def read_km2_info(data: bytes) -> dict:
    """Read the header and info section of a KM2 file (formats 1.3 to 1.5)."""

    def need(offset, size):
        if offset + size > len(data):
            raise Km2Error("file is truncated")

    need(0, 6)
    if data[:4] != b"KMKL":
        raise Km2Error("not a KM2 file (bad magic)")
    major, minor = data[4], data[5]
    if major != 1 or not 3 <= minor <= 5:
        raise Km2Error(f"unsupported KM2 version {major}.{minor}")

    if minor >= 4:
        need(6, 6)
        string_count, info_count, _rule_count = struct.unpack_from("<HHH", data, 6)
        offset = 18 if minor >= 5 else 16  # 1.5 has 5 option bytes plus 1 padding byte
    else:
        need(6, 4)
        string_count, _rule_count = struct.unpack_from("<HH", data, 6)
        info_count = 0
        offset = 14

    for _ in range(string_count):
        need(offset, 2)
        length = struct.unpack_from("<H", data, offset)[0]
        offset += 2 + length * 2
        need(offset, 0)

    info = {"version": f"{major}.{minor}"}
    for _ in range(info_count):
        need(offset, 6)
        key = data[offset:offset + 4][::-1].decode("latin-1")
        length = struct.unpack_from("<H", data, offset + 4)[0]
        need(offset + 6, length)
        value = data[offset + 6:offset + 6 + length]
        offset += 6 + length
        if key in ("name", "desc", "font"):
            info[key] = value.decode("utf-8", errors="replace").rstrip("\x00").strip()
        elif key == "icon":
            info["icon"] = value
    return info


def icon_type(data: bytes):
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return "image/png"
    if data[:2] == b"BM":
        return "image/bmp"
    if data[:4] == b"\x00\x00\x01\x00":
        return "image/x-icon"
    if data[:3] == b"\xff\xd8\xff":
        return "image/jpeg"
    return None


def slug(path: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", Path(path).stem.lower()).strip("-")


def git(*args) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--commit", default=os.environ.get("GITHUB_SHA"), help="commit to pin download links to (default: HEAD)")
    parser.add_argument("--output", default=str(ROOT / "catalog.json"))
    args = parser.parse_args()
    commit = args.commit or git("rev-parse", "HEAD")

    config = yaml.safe_load((ROOT / "catalog.yml").read_text(encoding="utf-8"))
    languages = config.get("languages", {})
    errors, keyboards, seen_ids, listed_files = [], [], set(), set()

    for entry in config.get("keyboards", []):
        file = entry["file"]
        listed_files.add(file)
        if not entry.get("listed", True):
            continue
        path = ROOT / file
        if not path.is_file():
            errors.append(f"{file}: file not found")
            continue
        data = path.read_bytes()
        try:
            info = read_km2_info(data)
        except Km2Error as error:
            errors.append(f"{file}: {error}")
            continue

        for code in entry.get("languages", []):
            if code not in languages:
                errors.append(f"{file}: unknown language code '{code}'")

        keyboard_id = entry.get("id") or slug(file)
        if keyboard_id in seen_ids:
            errors.append(f"{file}: duplicate id '{keyboard_id}'")
        seen_ids.add(keyboard_id)

        name = entry.get("name") or info.get("name")
        if not name:
            errors.append(f"{file}: no name in the .km2; add one in catalog.yml")
            continue

        keyboard = {
            "id": keyboard_id,
            "name": name,
            "description": info.get("desc", ""),
            "font": info.get("font", ""),
            "languages": entry.get("languages", []),
            "author": entry.get("author", ""),
            "official": bool(entry.get("official", False)),
            "file": file,
            "url": f"https://raw.githubusercontent.com/{REPO}/{commit}/{quote(file)}",
            "size": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "km2_version": info["version"],
        }
        icon = info.get("icon")
        if icon:
            mime = icon_type(icon)
            if mime:
                keyboard["icon"] = f"data:{mime};base64,{base64.b64encode(icon).decode('ascii')}"
            else:
                print(f"warning: {file}: icon is in an unknown format, leaving it out", file=sys.stderr)
        keyboards.append(keyboard)

    on_disk = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*.km2") if ".git" not in p.parts}
    for missing in sorted(on_disk - listed_files):
        print(f"warning: {missing} is not in catalog.yml", file=sys.stderr)

    if errors:
        for error in errors:
            print(f"error: {error}", file=sys.stderr)
        return 1

    catalog = {
        "format": 1,
        "commit": commit,
        "languages": languages,
        "keyboards": keyboards,
    }
    Path(args.output).write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(keyboards)} keyboards to {os.path.relpath(args.output, ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
