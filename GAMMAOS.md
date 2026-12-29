# What GammaOS changes in the maker's firmware

Checked 2026-12-29. "Firmware" here means everything under the Android system: bootloader, kernel, drivers
(`vendor`, `odm`, kernel modules), device tree and boot image. GammaOS's launcher, apps and settings in the system
image are not counted.

Two kinds of evidence, kept apart:

- **Measured:** files compared. Done for the Anbernic RG Cube only.
- **Release notes:** what GammaOS's own [GitHub releases](https://github.com/TheGammaSqueeze?tab=repositories) say.
  Nothing else was downloaded, so nothing outside the Cube is confirmed.

Most "full" releases do not list which parts they write. "Root" means Magisk added to the boot image.

## Anbernic RG Cube (measured, GammaOS Next 1.2)

Compared with Anbernic's 1.13 (where its update files give checksums) and with Anbernic's full 1.10 package.

| Part | What GammaOS 1.2 has |
|---|---|
| Bootloader, trusted OS, modem, sound, power and sensor parts, and four signature lists (14 files) | Anbernic 1.13, byte for byte |
| `vendor_dlkm` (kernel modules) | Anbernic's signature is intact |
| `boot` | Root (Magisk) added; re-signed. The kernel itself is Anbernic's 1.13 |
| `vendor_boot`, `dtbo` | Re-signed with another key. What differs inside was not determined |
| `vendor` (drivers) | Rebuilt in another file system (ext4 instead of EROFS), with GammaOS's own files added |
| `odm` | No longer matches Anbernic's signature. No difference found in the files that could be read; most could not |

Added to `vendor` (names not in Anbernic's 1.10):

- controls and lights: `gammapad`, `gammargb`, `init.joypad_control.rc`, a key layout for GammaOS's virtual pad
- speed and fan: `setclock_max/powersave/stock.sh`, `setfan_auto/cool/max/off.sh`, `init.gammaos_fan.rc`,
  `init.gammaos_power.rc`
- sound: the speaker preset `Sparkle-Cube.txt`
- first-start scripts: `setup.sh`, `customization.sh`, `customizationload.sh`

Present in Anbernic's 1.10 and absent from GammaOS: three chip-maker apps (LogManager, ProxyNFwLocation,
UASetting) and ten small overlay packages. Since the comparison crosses 1.10 and 1.13, some of this may be
Anbernic's own change. File contents were mostly not compared, because Anbernic's files are compressed.

These changes are features and settings. No sign was found of newer GPU or other drivers on the Cube.

## Other devices (release notes only)

### Changes drivers, kernel, clocks or bootloader

| Device | Latest release | What the notes say changes |
|---|---|---|
| Anbernic RG DS | [v1.4.4](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v1.4.4-ANBERNICRGDS) | Kernel built from source; writes bootloader and recovery; overclock/undervolt (a stock-clock build exists); faster charging; audio, screen and SD card fixes |
| Anbernic RG DS Plus | [v1.4.4](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v1.4.4-ANBERNICRGDSPLUS) | Audio, touch, Wi-Fi and battery drivers. Runs from the SD card; internal firmware untouched |
| Anbernic RG405M, RG405V, RG505 | [v1.1.0](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.1.0-ANBERNICT618), on top of [v1.5.1](https://github.com/TheGammaSqueeze/GammaOS/releases/tag/GammaOS_v1.5.1) | Vendor-level changes, newer graphics libraries; v1.5.1 swaps GPU drivers and raises clocks; root |
| MANGMI Air X | [v1.2.0](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.2.0-MANGMIAIRX) | 2025 GPU driver, support for new screen revisions, thermal tuning |
| Anbernic RG Vita Pro | [v1.3.0](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v1.3.0-ANBERNICRGVITAPRO) | CPU and GPU overclock with raised voltage (a stock-clock build exists); Bluetooth fix |
| AYANEO Pocket Air Mini | [v1.3.1](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v1.3.1-AYANEOPOCKETAIRMINI) | GPU overclock, fan and video fixes; optional experimental bootloader |
| Anbernic RG Rotate | [v1.4.1](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v1.4.1-ANBERNICRGROTATE) | Custom first-stage bootloader, added in v1.4.0 |
| GameMT E6 Max | [v1.1.0](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.1.0-GAMEMTE6MAX) | Changes to the vendor stack; root; keeps GameMT's old kernel |

### Root, plus changes the notes describe only loosely

The notes mention tuning or "vendor stability improvements" without naming files.

| Device | Latest release |
|---|---|
| Anbernic RG406H | [v1.2.0](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.2.0-ANBERNIC406H) |
| Anbernic RG406V | [v1.2.0](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.2.0-ANBERNIC406V) |
| Anbernic RG556 | [v1.2.0](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.2.0-ANBERNICRG556) |
| Anbernic RG476H | [v1.2.0](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.2.0-ANBERNICRG476H) |
| Anbernic RG Slide | [v1.2.0](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.2.0-ANBERNICRGSLIDE) |
| Anbernic RG477M | [v1.2.1](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.2.1-ANBERNICRG477M) |
| Anbernic RG477V | [v1.2.1](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.2.1-ANBERNICRG477V) |
| Anbernic RG557 (not for units shipped with stock 1.26) | [v1.2.1](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.2.1-ANBERNICRG557) |

### Root only, as far as the notes say

AYANEO Pocket Micro, KTPocket KT-R1 (also an audio fix), Retroid Pocket 4 Pro, Retroid Pocket Classic (do not
flash units made March 2026 or later), ZPG A1 Unicorn.

### Unclear

Anbernic RG Vita ([v1.3.1](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v1.3.1-ANBERNICRGVITA)):
"device-level" fixes, not named.

### Replacement systems, run from an SD card or older

- GammaOS Next v1.4.1 for TrimUI Brick, MagicX Mini Zero 28, XU/Retro X20 V32 and Zero 40, and GKD 350H Ultra runs
  from the SD card and leaves the maker's internal firmware alone. What the card's own kernel changes is not said.
- [GammaOS Core](https://github.com/TheGammaSqueeze/GammaOSCore/releases) (rooted Android TV 13, last release
  February 2025) replaces the system on Anbernic RG353/RG503/RG ARC, several Powkiddy, GameMT, GKD, Miyoo Flip,
  TrimUI and MagicX devices. The GKD Bubble and Miyoo Flip also need a bootloader step.
- [GammaOS for RK3566](https://github.com/TheGammaSqueeze/GammaOS-RK3566/releases) (RG353, RG ARC) updates the Mali
  GPU drivers.

## Choosing firmware for Thimsy

Decided by the owner, 2026-12-29: use GammaOS's firmware where it makes a difference, and the maker's own
everywhere else. Root access alone is not counted as a difference here.

- **RG Cube:** GammaOS 1.2's firmware is what Thimsy has been tested on. It is partly GammaOS's work and includes
  Magisk, so publishing it republishes more than Anbernic's files.
- **Where GammaOS may beat the maker's firmware:** RG DS (kernel from source, audio and charging work), MANGMI Air X
  and the T618 Anbernics (newer GPU drivers). These rest on release notes and are untested by us.
- **Where it adds little underneath:** the root-only devices.

## Newer firmware than the maker offers

| Device | Through GammaOS | From the maker | Result |
|---|---|---|---|
| RG Cube | 1.13 parts inside GammaOS 1.2 | full package 1.10; updates up to 1.16 | GammaOS is newer than any full package found |
| RG Vita Pro | stock image 1.12, linked in the notes | updates up to 1.15; no full package found | GammaOS links a full package we had not found |
| RG Cube | stock link in the notes | the same 1.10 package | nothing newer |
| AYANEO Pocket Air Mini | stock package dated 2025-11-25 | 2026-07-16 | maker is newer |

Which stock version each other GammaOS image is built on is not in its notes. Finding out means downloading the image
and reading it.

## Not checked

- No firmware besides the RG Cube's was downloaded or compared.
- GammaOS's source repositories, including `GammaOSCoreVendor`, were not read.
- Licences and redistribution permission were not checked.
