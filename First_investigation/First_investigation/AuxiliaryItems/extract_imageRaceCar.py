from PIL import Image
import numpy as np
import os

def extract_4lsb_triangle(image_path: str, output_path: str = "hidden_message_4lsb.png") -> None:
    """
    Extract the 4 least-significant bits from each RGB channel for the triangle bounded
    by the main diagonal (y = x), scanned diagonal-by-diagonal. Saves raw bytes to output_path.
    """
    if not os.path.isfile(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")

    # Load image and ensure RGB numpy array
    with Image.open(image_path) as im:
        rgb = np.asarray(im.convert("RGB"))

    height, width = rgb.shape[:2]
    limit = min(height, width)

    bits = []

    # Traverse diagonals 0..limit-1. Each diagonal d has pixels (x=i, y=d-i) for i in 0..d
    for d in range(limit):
        for i in range(d + 1):
            x = i
            y = d - i
            # row index = y, column index = x
            r, g, b = rgb[y, x]
            # Extract 4 LSBs from each channel, MSB-first within those 4 bits
            for color in (r, g, b):
                bits.extend([(color >> shift) & 1 for shift in range(3, -1, -1)])

    # Pad to full bytes
    rem = len(bits) % 8
    if rem:
        bits.extend([0] * (8 - rem))

    # Convert to bytes (explicit dtype to avoid surprises)
    bit_array = np.asarray(bits, dtype=np.uint8)
    packed = np.packbits(bit_array)
    data = packed.tobytes()

    # Ensure output directory exists
    out_dir = os.path.dirname(os.path.abspath(output_path))
    if out_dir and not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)

    with open(output_path, "wb") as f:
        f.write(data)

    print(f"[+] Extracted {len(data)} bytes -> {output_path}")


if __name__ == "__main__":
    # quick usage example: change the first arg to your image path and second to desired .bin file
    extract_4lsb_triangle("RaceCar.png", "hidden_RaceCar.png")
