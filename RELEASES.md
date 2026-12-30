# Firmware releases

One GitHub release per firmware: the whole original archive as the maker
published it, split into `.partNNN` pieces only when a file exceeds the
1,900 MiB part size (GitHub release assets are limited to 2 GiB).
Every release records where the firmware was originally sourced, how its
integrity was verified, and how and when it was verified as the latest
available version. See [docs/RELEASE-PROCESS.md](docs/RELEASE-PROCESS.md)
and [manifest.json](manifest.json).

| Device | OS | Version | Release | Original source | Verified latest | Primary file sha256 |
|---|---|---|---|---|---|---|
| TrimUI Smart | linux | 1.0.0 (20240511) | [trimui-smart/linux-1-0-0-20240511](https://github.com/KristopherTadlock/thimsy-firmware/releases/tag/trimui-smart/linux-1-0-0-20240511) | [https://trimui.com/pages/trimui-smart-firmware](https://trimui.com/pages/trimui-smart-firmware) | 2026-12-29 | `20dd7c59b19cf845d2f2756f2c1f9f1679ee4cae6673da1775d6f16d3402a7c0` |
| TrimUI Brick Pro | linux | 1.1.1 (20260717) | [trimui-brick-pro/linux-1-1-1-20260717](https://github.com/KristopherTadlock/thimsy-firmware/releases/tag/trimui-brick-pro/linux-1-1-1-20260717) | [https://github.com/trimui/firmware_brickpro/releases/tag/v1.1.1-20260717](https://github.com/trimui/firmware_brickpro/releases/tag/v1.1.1-20260717) | 2026-12-29 | `385cd2affdd9f6d73421012c8c6a78ef601f69589d5addb6b0a6b01b335102d1` |
| FunKey S | linux | 2.3.0 | [funkey-s/linux-2-3-0](https://github.com/KristopherTadlock/thimsy-firmware/releases/tag/funkey-s/linux-2-3-0) | [https://github.com/FunKey-Project/FunKey-OS/releases/tag/FunKey-OS-2.3.0](https://github.com/FunKey-Project/FunKey-OS/releases/tag/FunKey-OS-2.3.0) | 2026-12-29 | `8fde490d653a3a8e4d3c115668e3826d1493e74f1021c2f1447f643ceeec46d5` |
| TrimUI Brick Hammer Pro U | android | 20261207.105831 (Android 15) | [trimui-brick-hammer-pro-u/android-20261207-105831-android-15](https://github.com/KristopherTadlock/thimsy-firmware/releases/tag/trimui-brick-hammer-pro-u/android-20261207-105831-android-15) | [https://github.com/trimui/ota/releases/tag/tg4070](https://github.com/trimui/ota/releases/tag/tg4070) | 2026-12-29 | `7f4cf7141332ef24c0ef7c4d8191881ecc4f519c319d77854e4fdcbf62ae44cd` |
| TrimUI Brick / Brick Hammer | linux | 1.1.1 (20251126) | [trimui-brick/linux-1-1-1-20251126](https://github.com/KristopherTadlock/thimsy-firmware/releases/tag/trimui-brick/linux-1-1-1-20251126) | [https://trimui.com/pages/trimui-brick-firmware](https://trimui.com/pages/trimui-brick-firmware) | 2026-12-29 | `bb7cf5cf17aab9f23cda4981622e0a3e7a41ce692f6760c9efc456039348f865` |
| TrimUI Smart Pro | linux | 1.1.1 (20251128) | [trimui-smart-pro/linux-1-1-1-20251128](https://github.com/KristopherTadlock/thimsy-firmware/releases/tag/trimui-smart-pro/linux-1-1-1-20251128) | [https://trimui.com/pages/trimui-smart-pro-firmware](https://trimui.com/pages/trimui-smart-pro-firmware) | 2026-12-29 | `b1278652eddfd0adcf7fe6733ca3ee5ddf319ee11eae77c9a8ced99d0f64b059` |
| MagicX Mini Zero 28 | android | 2.1 | [magicx-mini-zero-28/android-2-1](https://github.com/KristopherTadlock/thimsy-firmware/releases/tag/magicx-mini-zero-28/android-2-1) | [https://github.com/Magicx-Breeze/Dawn/releases/tag/Mini28_V2.1](https://github.com/Magicx-Breeze/Dawn/releases/tag/Mini28_V2.1) | 2026-12-29 | `5a0148048631d15d24f059380e15b3788c7c9f8bdffe81bd406e0d092fedcbfb` |
| MagicX XU20 V32 | android | 1 (2025-09-12 update) | [magicx-xu20-v32/android-1-2025-09-12-update](https://github.com/KristopherTadlock/thimsy-firmware/releases/tag/magicx-xu20-v32/android-1-2025-09-12-update) | [https://github.com/Magicx-Breeze/XU20_V32/releases/tag/XU20_v1](https://github.com/Magicx-Breeze/XU20_V32/releases/tag/XU20_v1) | 2026-12-29 | `373e335fa536e8656333eb1d321d896c482d99714819890aaf175ffa5b376822` |
| MagicX Zero 40 | android | 1 | [magicx-zero-40/android-1](https://github.com/KristopherTadlock/thimsy-firmware/releases/tag/magicx-zero-40/android-1) | [https://github.com/Magicx-Breeze/Zero40/releases/tag/Zero40_V1](https://github.com/Magicx-Breeze/Zero40/releases/tag/Zero40_V1) | 2026-12-29 | `2c7ec1f4e0ce6a01fc0e5f069d9f014a623c99a6c679ec5fa5a2cae6dd38d442` |
