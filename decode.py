import sys
from PIL import Image


def extract_message(image_path: str) -> str:
    img = Image.open(image_path).convert("RGB")
    bits = []

    for r, g, b in img.getdata():
        for val in (r, g, b):
            bits.append(str(val & 1))

    data = bytearray()
    for i in range(0, len(bits) - 7, 8):
        byte_val = int("".join(bits[i : i + 8]), 2)
        if byte_val == 0:
            break
        data.append(byte_val)

    return data.decode("utf-8", errors="replace")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python decode.py <image.png>")
        sys.exit(1)
    print(extract_message(sys.argv[1]))
