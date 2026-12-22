# Paprium — Copyright screen freeze patch

An unofficial patch for the original 8 MiB Paprium ROM to address the copyright-screen freeze on my Japanese Sega Mega Drive Model 1 (VA5). Tested working with a Mega EverDrive Pro.
The patch bypasses a hardware-detection subroutine during Paprium's startup sequence. 

Hope it helps others too - Ryan Schlegl


## Original code:
At ROM offset 0x0BCA56:
JSR $000BC6BC

This calls a subroutine that includes vertical blank synchronization and a RAM probe.

On my HAA-2510 VA5, execution fails to progress normally when this routine is called.
## Patched code:
MOVEQ #1,D0
NOP
NOP

Instead of executing the subroutine, the patch supplies a fixed return value of 1 in the D0 register and continues execution.

## Confirmed working hardware

| Component | Configuration |
| --- | --- |
| Console | Sega Mega Drive Model 1 (NTSC-J) |
| Model | HAA-2510 |
| Motherboard | VA5 |
| I/O controller | Sega 315-5402 |
| VDP | Sega 315-5313 |
| CPU | Motorola MC68000P8 |
| Flash cartridge | Mega EverDrive Pro |
| Extension Unit | OFF |
| Mega-CD / 32X | Not connected |

Other motherboard revisions and flash cartridges have not been tested.

## Usage

Requires Python 3. No additional packages are needed.

1. Place your own unmodified original ROM, named `paprium.md`, beside the script.
2. Run:

   ```sh
   python paprium-copyright-screen-freeze-patch.py
   ```

   Alternatively, specify an input and output filename:

   ```sh
   python paprium-copyright-screen-freeze-patch.py "original.md" -o "patched.md"
   ```

3. Copy the generated `Paprium (World) Copyright Screen Freeze Fix RS.md` to the EverDrive SD card.
4. Set Extension Unit to OFF and launch the patched ROM from a cold boot.

The patcher validates the input and output hashes, leaves the source ROM unchanged and refuses to overwrite existing files. No other ROM patches are required.

## Supported ROM

Only the exact unmodified original ROM is accepted.

| Property | Original | Patched |
| --- | --- | --- |
| Size | 8,388,608 bytes | 8,388,608 bytes |
| SHA-1 | `4a19ede704070a99a07bc189864915c415cca222` | `931f83f4bd0e6f0cceb83fa0f3446617bc22af06` |
| SHA-256 | `f9192ac55b915ac65765688bd4944c98d4ebe2ea994e6d312e2e6e52f7e79d09` | `1449a05b215413d13089bf69671bf995f988edaf7c76f5d3bf45d2554c63deda` |

## Patch details

ROM file offset: `0x0BCA56`

| | Bytes | Motorola 68000 |
| --- | --- | --- |
| Original | `4E B9 00 0B C6 BC` | `JSR $000BC6BC` |
| Patched | `70 01 4E 71 4E 71` | `MOVEQ #1,D0; NOP; NOP` |

The six-byte subroutine call is replaced with a fixed value in D0 and two NOP instructions. All other bytes, including the ROM header and checksum field, are preserved.

## Distribution

This release contains only the Python patcher and documentation. No game ROM is included. Use your own lawfully obtained original ROM.
