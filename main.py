"""One Falling Bowl, Five Still Steaming — and the Cat Has Both Paws Up.

Writes the entry illustration (1024x1024 JPEG) to MAKEFUN_OUTPUT_DIR/entry.png.
Standard library only; the image ships as base64 text beside this file.
"""
import base64
import os
import struct


def jpeg_size(data):
    """Parse JPEG SOF markers with the standard library to get dimensions."""
    assert data[:2] == b"\xff\xd8", "not a JPEG"
    i = 2
    while i < len(data) - 9:
        assert data[i] == 0xFF, "bad JPEG marker"
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        length = struct.unpack(">H", data[i + 2:i + 4])[0]
        i += 2 + length
    raise ValueError("no JPEG SOF marker found")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry_data.txt"), "r", encoding="ascii") as f:
        data = base64.b64decode("".join(f.read().split()))
    width, height = jpeg_size(data)
    assert width <= 1024 and height <= 1024, (width, height)
    assert len(data) <= 1048576, len(data)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as f:
        f.write(data)
    print("wrote", out_path, len(data), "bytes")


if __name__ == "__main__":
    main()
