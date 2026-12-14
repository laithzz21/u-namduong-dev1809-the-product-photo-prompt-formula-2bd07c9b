#!/usr/bin/env python3
"""Reusable product-photo prompt formula entry for make.fun."""
import os

ENTRY = """PRODUCT PHOTO PROMPT FORMULA
[Product: exact item, material, colour, finish, label text] on [background: seamless colour/surface, props], [lighting: softbox/window, direction, shadows], [angle: 3/4, eye-level, hero], [lens: 85mm, f/8, sharp focus], [style: minimalist e-commerce, true colour, ultra-detailed], square 1:1. Negative: no hands, blur, distortion, extra logos, clutter, watermark.
Example: Matte black ceramic mug, glossy glaze, white 'BREW' text, on seamless warm-grey studio backdrop with oak coaster, soft left window light, gentle shadow, 3/4 eye-level hero angle, 85mm f/8, minimalist e-commerce, true colour, ultra-detailed, square 1:1. Negative: no hands, steam, blur, distortion, clutter, watermark.
"""


def validate(text):
    """Enforce the competition gate before writing anything."""
    if not 1 <= len(text) <= 780:
        raise ValueError(f"char gate failed: {len(text)} not in 1..780")
    words = len(text.split())
    if words > 115:
        raise ValueError(f"word gate failed: {words} > 115")
    if not text.endswith("\n") or text.endswith("\n\n"):
        raise ValueError("entry must end with exactly one trailing newline")
    for slot in ("[Product:", "[background:", "[lighting:", "[angle:",
                 "[lens:", "[style:", "Negative:", "Example:"):
        if slot not in text:
            raise ValueError(f"missing required slot: {slot}")
    return words


def output_dir():
    """Prefer $MAKEFUN_OUTPUT_DIR, then /output if present, else cwd."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        os.makedirs(env_dir, exist_ok=True)
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.getcwd()


def main():
    validate(ENTRY)
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    # Read back and verify byte-for-byte, then re-validate what landed.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("read-back mismatch: entry.txt differs from ENTRY")
    validate(written.decode("utf-8"))
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
