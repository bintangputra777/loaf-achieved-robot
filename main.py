"""Loaf Achieved — entry program.

Copies the prebuilt 1024x1024 picture to /output/entry.png.
The judge repo is read-only, so this never re-renders at judge time;
scripts/render.py is the source that produced assets/entry.png.
"""
import os
import shutil

def main() -> None:
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "entry.png")
    with open(src, "rb") as fh:  # fail loudly rather than ship a broken picture
        assert fh.read(8) == b"\x89PNG\r\n\x1a\n", "assets/entry.png is not a PNG"
    assert os.path.getsize(src) <= 1_048_576, "entry.png over the 1 MiB gate"
    for base in ("/output", "output"):
        try:
            os.makedirs(base, exist_ok=True)
            tmp = os.path.join(base, ".entry.png.tmp")
            shutil.copyfile(src, tmp)
            os.replace(tmp, os.path.join(base, "entry.png"))
            return
        except OSError:
            continue
    raise OSError("no writable output directory")

if __name__ == "__main__":
    main()
