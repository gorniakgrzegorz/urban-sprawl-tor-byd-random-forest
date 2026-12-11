#!/usr/bin/env python3
"""Tworzy kopie WebP obrazów JPG i PNG z docs/assets (jakość 82); pomija, gdy WebP nie jest mniejszy."""
import os, sys
from PIL import Image
root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs", "assets")
a = b = n = 0
for d, _, fs in os.walk(root):
    for f in fs:
        if not f.lower().endswith((".jpg", ".png")) or "orcid" in f or "anim/klatki" in d.replace("\\", "/"):
            continue
        src = os.path.join(d, f); dst = os.path.splitext(src)[0] + ".webp"
        if not os.path.exists(dst):
            Image.open(src).save(dst, "WEBP", quality=82, method=4)
        if os.path.getsize(dst) >= os.path.getsize(src):
            os.remove(dst); continue
        a += os.path.getsize(src); b += os.path.getsize(dst); n += 1
print("WebP: %d plików, %.1f MB -> %.1f MB" % (n, a / 1e6, b / 1e6))
