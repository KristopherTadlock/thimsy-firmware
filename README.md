# Thimsy firmware

The original firmware of retro handhelds, one pack per device, for the Thimsy
installer. The installer takes the Android system from Thimsy OS and the parts
only the device's maker can supply (kernel, drivers, bootloader, modem) from
here, checks every file and puts the two together on your computer.

**Status:** just started. No pack has been published yet.

## What a pack holds

- Only what a device needs to start and to run its hardware. No games, no apps
  and no system image of the maker's.
- A list of its files with size and sha256, the firmware version, and where it
  came from.
- The files as the maker published them. Changes that Thimsy makes are applied
  by the installer and are not part of a pack.

Packs are published as releases, one per device and version. A published pack
is never changed: a correction gets a new version.

## Who owns these files

The makers of the devices and chips do. Thimsy OS did not make them, claims no
rights to them and has no agreement with the makers. The list of files, the
tools and the documents in this repository are the project's own work. If you
hold the rights to a file and want it removed, open an issue and it will be
taken down.

## Devices

| Device | Chip | Id | Pack |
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
| TrimUI Brick | Allwinner A133P | `trimui-brick` | not added |
| MagicX Mini Zero 28 | Allwinner A133P | `magicx-mini-zero-28` | not added |
| MagicX XU20 V32 | Allwinner A133P | `magicx-xu20-v32` | not added |
| MagicX Zero 40 | Allwinner A133P | `magicx-zero-40` | not added |
| GKD 350H Ultra | Rockchip RK3576S | `gkd-350h-ultra` | not added |

These are the Android devices the installer knows. Every handheld found so far, with where its original firmware can be had, is in [DEVICES.md](DEVICES.md).

## The device list

[devices.json](devices.json) holds the data and [DEVICES.md](DEVICES.md) is the
table made from it. After changing the data:

    python tools/devices.py build
    python tools/devices.py check
