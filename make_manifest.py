#!/usr/bin/env python3
"""Run inside your copy of the GitHub repo: writes manifest.txt for launcher/ and mods/.
Usage: python make_manifest.py path/to/include/launcher/bootui.h
The rules below match src/update/updater.c: one bad line makes the launcher reject the whole list."""
import hashlib, pathlib, re, sys
if len(sys.argv) != 2:
    sys.exit(__doc__)
m = re.search(r'#define\s+BOOTUI_VERSION\s+"(v\d+)"', pathlib.Path(sys.argv[1]).read_text())
if not m:
    sys.exit("BOOTUI_VERSION not found")
prx = pathlib.Path("launcher/GTASA_CUSA26618_Menu.prx")
if not prx.is_file():
    sys.exit("missing " + prx.as_posix())
files = [prx] + sorted(p for p in pathlib.Path("mods").glob("*/*") if p.is_file())
if len(files) > 32:
    sys.exit("too many files: the launcher reads at most 32")
out = ["version=" + m[1]]
for p in files:
    name, d = p.as_posix(), p.read_bytes()
    if len(name) > 127 or any(s.startswith(".") or not re.fullmatch(r"[A-Za-z0-9_.-]+", s) for s in p.parts):
        sys.exit("rename this (letters, numbers, _ - . only, no spaces): " + name)
    if not 0 < len(d) <= 16 * 1024 * 1024:
        sys.exit("empty or over 16 MB: " + name)
    out.append(f"file={name}|{len(d)}|{hashlib.sha256(d).hexdigest()}")
pathlib.Path("manifest.txt").write_bytes(("\n".join(out) + "\n").encode())
print("\n".join(out))
