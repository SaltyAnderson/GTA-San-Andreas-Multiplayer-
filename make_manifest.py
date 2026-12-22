#!/usr/bin/env python3
"""Run inside your copy of the GitHub repo: writes manifest.txt for launcher/ and mods/.
Usage: python make_manifest.py v53"""
import hashlib, pathlib, sys
if len(sys.argv) != 2:
    sys.exit(__doc__)
out = ["version=" + sys.argv[1]]
for p in sorted(pathlib.Path("launcher").glob("*.prx")) + sorted(pathlib.Path("mods").glob("*/*")):
    d = p.read_bytes()
    out.append(f"file={p.as_posix()}|{len(d)}|{hashlib.sha256(d).hexdigest()}")
pathlib.Path("manifest.txt").write_bytes(("\n".join(out) + "\n").encode())
print("\n".join(out))
