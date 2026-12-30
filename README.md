# Thimsy firmware

The original firmware of retro handhelds, one release per firmware, for the
Thimsy installer.

**Status:** batch 1 published 2026-12-29: 9 releases (TrimUI Smart, Brick
Pro, Brick / Brick Hammer, Brick Hammer Pro U and Smart Pro, FunKey S, and
MagicX Mini Zero 28, XU20 V32 and Zero 40). See [RELEASES.md](RELEASES.md)
for the table and [manifest.json](manifest.json) for the machine-readable
record.

## What a release holds

- The whole original firmware archive, byte-identical to what the maker
  published, including every variant in the source release (card sizes,
  ADB-root builds, update and delta packages). Non-firmware assets such as
  SDKs are excluded and the exclusion is recorded.
- Files over 1,900 MiB are split into `.part001`, `.part002`, ... pieces to
  fit GitHub's 2 GiB release-asset limit; reassembly is plain concatenation
  in part order, with sha256 for each part and for the reassembled whole.
- `SHA256SUMS.txt` and `provenance.json`: where the firmware was originally
  sourced, how its integrity was verified (sha256 and size, compared with
  the source-published checksum or asset digest where one exists), and how
  and when it was verified as the latest available version.

The full method is in [docs/RELEASE-PROCESS.md](docs/RELEASE-PROCESS.md).
A published release is never silently changed: a correction gets a new
release with the reason documented. Firmware whose newest version cannot be
sourced or verified waits rather than being published as an older version.

## Who owns these files

The makers of the devices and chips do. Thimsy OS did not make them, claims no
rights to them and has no agreement with the makers. The list of files, the
tools and the documents in this repository are the project's own work. If you
hold the rights to a file and want it removed, open an issue and it will be
taken down.

## Devices

The Android devices the installer knows; "not added" means no release yet.
Every published release, including Linux devices, is in
[RELEASES.md](RELEASES.md).

| Device | Chip | Id | Release |
|---|---|---|---|
| Anbernic RG Cube | Unisoc T820 | `anbernic-rg-cube` | not added |
| Anbernic RG556 | Unisoc T820 | `anbernic-rg556` | not added |
| Anbernic RG406H | Unisoc T820 | `anbernic-rg406h` | not added |
| Anbernic RG406V | Unisoc T820 | `anbernic-rg406v` | not added |
| Anbernic RG476H | Unisoc T820 | `anbernic-rg476h` | not added |
| Anbernic RG Slide | Unisoc T820 | `anbernic-rg-slide` | not added |
| Anbernic RG405M | Unisoc T618 | `anbernic-rg405m` | not added |
| Anbernic RG405V | Unisoc T618 | `anbernic-rg405v` | not added |
| Anbernic RG505 | Unisoc T618 | `anbernic-rg505` | not added |
| Anbernic RG Vita | Unisoc T618 | `anbernic-rg-vita` | not added |
| Anbernic RG Rotate | Unisoc T618 | `anbernic-rg-rotate` | not added |
| Anbernic RG557 | MediaTek Dimensity 8300 | `anbernic-rg557` | not added |
| Anbernic RG477M | MediaTek Dimensity 8300 | `anbernic-rg477m` | not added |
| Anbernic RG477V | MediaTek Dimensity 8300 | `anbernic-rg477v` | not added |
| Anbernic RG Vita Pro | Rockchip RK3576 | `anbernic-rg-vita-pro` | not added |
| Anbernic RG DS | Rockchip RK3568 | `anbernic-rg-ds` | not added |
| Anbernic RG DS Plus | Rockchip RK3568 | `anbernic-rg-ds-plus` | not added |
| KTPocket KT-R1 | MediaTek Helio G99 | `ktpocket-kt-r1` | not added |
| ZPG A1 Unicorn | MediaTek Helio G99 | `zpg-a1-unicorn` | not added |
| AYANEO Pocket Micro | MediaTek Helio G99 | `ayaneo-pocket-micro` | not added |
| Retroid Pocket 4 Pro | MediaTek Dimensity 1100 | `retroid-pocket-4-pro` | not added |
| Retroid Pocket Classic | Qualcomm Snapdragon G1 Gen 2 | `retroid-pocket-classic` | not added |
| AYANEO Pocket Air Mini | MediaTek Helio G90T | `ayaneo-pocket-air-mini` | not added |
| GameMT E6 MAX | Allwinner A527 | `gamemt-e6-max` | not added |
| MANGMI Air X | Qualcomm Snapdragon 662 | `mangmi-air-x` | not added |
| TrimUI Brick | Allwinner A133P | `trimui-brick` | [1.1.1 (20251126)](https://github.com/KristopherTadlock/thimsy-firmware/releases/tag/trimui-brick/linux-1-1-1-20251126) |
| MagicX Mini Zero 28 | Allwinner A133P | `magicx-mini-zero-28` | [2.1](https://github.com/KristopherTadlock/thimsy-firmware/releases/tag/magicx-mini-zero-28/android-2-1) |
| MagicX XU20 V32 | Allwinner A133P | `magicx-xu20-v32` | [1 (2025-09-12 update)](https://github.com/KristopherTadlock/thimsy-firmware/releases/tag/magicx-xu20-v32/android-1-2025-09-12-update) |
| MagicX Zero 40 | Allwinner A133P | `magicx-zero-40` | [1](https://github.com/KristopherTadlock/thimsy-firmware/releases/tag/magicx-zero-40/android-1) |
| GKD 350H Ultra | Rockchip RK3576S | `gkd-350h-ultra` | not added |

The list is being extended.
