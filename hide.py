import sys
from PIL import Image


def hide_message(input_path: str, output_path: str, message: str) -> None:
    img = Image.open(input_path).convert("RGB")
    width, height = img.size

    payload = message.encode("utf-8") + b"\x00"
    bits = "".join(f"{byte:08b}" for byte in payload)

    max_bits = width * height * 3
    if len(bits) > max_bits:
        raise ValueError(f"Message trop long ({len(bits)} bits > {max_bits} bits disponibles).")

    pixels = list(img.getdata())
    new_pixels = []
    bit_idx = 0
    total_bits = len(bits)

    for r, g, b in pixels:
        channels = [r, g, b]
        for c in range(3):
            if bit_idx < total_bits:
                bit_val = int(bits[bit_idx])
                channels[c] = (channels[c] & ~1) | bit_val
                bit_idx += 1
        new_pixels.append(tuple(channels))

    out_img = Image.new("RGB", (width, height))
    out_img.putdata(new_pixels)
    out_img.save(output_path, format="PNG")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python hide.py <cover.png> <output.png> <message>")
        sys.exit(1)
    hide_message(sys.argv[1], sys.argv[2], sys.argv[3])
