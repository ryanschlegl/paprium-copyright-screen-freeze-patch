#!/usr/bin/env python3
"""Paprium HAA-2510 VA5 copyright-screen freeze workaround (v1.0). Ryan Schlegl"""

import argparse
import hashlib
from pathlib import Path

VERSION = "1.0"
ROM_SIZE = 8 * 1024 * 1024
SOURCE_SHA1 = "4a19ede704070a99a07bc189864915c415cca222"
PATCHED_SHA1 = "931f83f4bd0e6f0cceb83fa0f3446617bc22af06"
OFFSET = 0x0BCA56
ORIGINAL = bytes.fromhex("4E B9 00 0B C6 BC")
REPLACEMENT = bytes.fromhex("70 01 4E 71 4E 71")


def patch_rom(data):
    """Validate an exact original ROM and return the minimally changed image."""
    digest = hashlib.sha1(data).hexdigest()
    if len(data) != ROM_SIZE or digest != SOURCE_SHA1:
        raise ValueError(
            "Unsupported ROM. Use the exact unmodified 8 MiB original.\n"
            f"  Expected: {ROM_SIZE} bytes, SHA-1 {SOURCE_SHA1}\n"
            f"  Found:    {len(data)} bytes, SHA-1 {digest}"
        )
    end = OFFSET + len(ORIGINAL)
    if data[OFFSET:end] != ORIGINAL:
        raise ValueError(f"Unexpected instruction at ROM offset 0x{OFFSET:06X}.")
    result = data[:OFFSET] + REPLACEMENT + data[end:]
    if hashlib.sha1(result).hexdigest() != PATCHED_SHA1:
        raise ValueError("Patched ROM failed output verification.")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rom", nargs="?", type=Path, default=Path("paprium.md"),
                        help="original ROM (default: paprium.md)")
    parser.add_argument("-o", "--output", type=Path,
                        help="output file (default: "
                             "Paprium (World) Copyright Screen Freeze Fix RS.md "
                             "beside "
                             "the input file)")
    parser.add_argument("--version", action="version", version=VERSION)
    args = parser.parse_args()
    source = args.rom
    target = args.output if args.output is not None else source.with_name(
        "Paprium (World) Copyright Screen Freeze Fix RS.md"
    )

    try:
        if source.resolve() == target.resolve():
            raise ValueError("Input and output must be different files.")
        result = patch_rom(source.read_bytes())
        # Exclusive creation: never overwrite an existing file.
        with target.open("xb") as out:
            out.write(result)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Error: {exc}\n")

    print(f"Created: {target}")
    print(f"Size:    {len(result)} bytes")
    print(f"SHA-1:   {PATCHED_SHA1}")
    print("Original ROM unchanged.")
    print("Disable Extension Unit on the Mega EverDrive Pro and cold boot.")


if __name__ == "__main__":
    main()
