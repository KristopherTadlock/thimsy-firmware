# Devices and their original firmware

<!-- Written by tools/devices.py from devices.json. Change devices.json, not this file. -->

As of 2026-12-29. This list says where original firmware can be found. It is not a list of packs: see the README for those.

- **228** devices looked into, and 95 more only named by custom firmware projects
- **111** with at least one original firmware file whose link opened
- **105** of these with a full package; the others only have updates or packages of unknown type
- **62** where no original firmware was found
- **12** built officially by LineageOS

## How to read it

- **Newest** is the highest version found, even if it exists only as an update. **Full package** is the newest complete one whose link opened: an update alone cannot supply a pack.
- "Opens" means the page or file listing answered. Unless a note says so, nothing was downloaded and the contents were not checked.
- "Third party" means somebody other than the maker published the file. Whether it is unchanged is not proven.
- A file date is the day the file was put online, not always the day of the release.
- Everything was read on a page or listing, unless it is marked "(inferred)".

## Overview

### abxylute

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [abxylute E1](#abxylute-e1) | not confirmed | Linux | none found | none found | none found | no |
| [abxylute One](#abxylute-one) | not confirmed | Android | none found | none found | none found | no |
| [abxylute One Pro](#abxylute-one-pro) | MediaTek Genio 510 | Android | version not stated: only over the air or announced, no file found, from the maker | none found | none found | no |

### Anbernic

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [Anbernic RG28XX](#anbernic-rg28xx) | Allwinner H700 | Linux | [1.1.3](https://anbernic.com/pages/system-update): full package, 2.2 GB, 2026-05-26, from the maker, link not checked | none found | [ROCKNIX](https://rocknix.org/devices/anbernic/rg28xx/), [Knulli](https://github.com/knulli-cfw/distribution/releases/tag/20250813), [muOS (MustardOS)](https://muos.dev/devices), [Batocera](https://batocera.org/download), [MinUI](https://github.com/shauninman/MinUI), [GarlicOS 2](https://github.com/GarlicOS/bootloader_anbernic_rg35xxplus) (community), [Stock OS Mod (cbepx-me)](https://github.com/cbepx-me/Anbernic-H700-RG-xx-StockOS-Modification), [BaseOS](https://github.com/pvaibhav/BaseOS), [NextUI](https://github.com/LoveRetro/NextUI/releases/tag/v6.15.0), [REG-Linux](https://reglinux.org/download/) (testing), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) | no |
| [Anbernic RG34XX](#anbernic-rg34xx) | Allwinner H700 | Linux | [1.0.6](https://anbernic.com/pages/system-update): full package, 2.3 GB, 2026-05-26, from the maker, link opens | [1.0.6](https://anbernic.com/pages/system-update), 2.3 GB | [ROCKNIX](https://rocknix.org/devices/anbernic/rg34xx/), [Knulli](https://github.com/knulli-cfw/distribution/releases/tag/20250813), [muOS (MustardOS)](https://muos.dev/devices), [Batocera](https://batocera.org/download), [MinUI](https://github.com/shauninman/MinUI), [Stock OS Mod (cbepx-me)](https://github.com/cbepx-me/Anbernic-H700-RG-xx-StockOS-Modification), [BaseOS](https://github.com/pvaibhav/BaseOS), [NextUI](https://github.com/LoveRetro/NextUI/releases/tag/v6.15.0), [REG-Linux](https://reglinux.org/download/) (testing), [Start-OS](https://github.com/plutoncas-spec/Start-OS) (community), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) | no |
| [Anbernic RG34XXSP](#anbernic-rg34xx-sp) | Allwinner H700 | Linux | [1.0.6](https://anbernic.com/pages/system-update): full package, 2.3 GB, 2026-05-26, from the maker, link opens | [1.0.6](https://anbernic.com/pages/system-update), 2.3 GB | [ROCKNIX](https://rocknix.org/devices/anbernic/rg34xx-sp/), [Knulli](https://github.com/knulli-cfw/distribution/releases/tag/20250813), [muOS (MustardOS)](https://muos.dev/devices), [Batocera](https://batocera.org/download), [MinUI](https://github.com/shauninman/MinUI), [Stock OS Mod (cbepx-me)](https://github.com/cbepx-me/Anbernic-H700-RG-xx-StockOS-Modification), [BaseOS](https://github.com/pvaibhav/BaseOS), [NextUI](https://github.com/LoveRetro/NextUI/releases/tag/v6.15.0), [RG OS](https://github.com/RGOS-CFW/RGOS), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) | no |
| [Anbernic RG35XX 2024](#anbernic-rg35xx-2024) | Allwinner H700 | Linux | 1.2.4 (inferred): type not stated, 2026-05-22, from the maker | none found | [ROCKNIX](https://rocknix.org/devices/anbernic/rg35xx-2024/), [Knulli](https://github.com/knulli-cfw/distribution/releases/tag/20250813), [muOS (MustardOS)](https://muos.dev/devices), [Batocera](https://batocera.org/download), [Stock OS Mod (cbepx-me)](https://github.com/cbepx-me/Anbernic-H700-RG-xx-StockOS-Modification), [REG-Linux](https://reglinux.org/download/) (testing) | no |
| [Anbernic RG35XX (2022/2023, first model)](#anbernic-rg35xx) | Actions ATM7039S (inferred) | Linux | 20231014: full package, 2023-10-14, from the maker | [230309](https://drive.google.com/drive/folders/1HfGCxkratM_zYiYfGWCrHZ1AynO3hIwU), 312 MB | [muOS (MustardOS)](https://muos.dev/devices) (testing), [GarlicOS](https://www.patreon.com/posts/garlicos-for-76561333) (inferred), [MinUI](https://github.com/shauninman/MinUI), [Koriki](https://github.com/rg35xx-cfw/Koriki/releases), [Batocera Lite](https://github.com/rg35xx-cfw/rg35xx-cfw.github.io/releases/tag/rg35xx_batocera_lite_alpha_v0.3) (testing), [Knulli](https://github.com/knulli-cfw/knulli-linux/releases/tag/20260511) (community) | no |
| [Anbernic RG35XX H](#anbernic-rg35xx-h) | Allwinner H700 | Linux | [1.2.4](https://anbernic.com/pages/system-update): full package, 2.3 GB, 2026-05-22, from the maker, link opens | [1.2.4](https://anbernic.com/pages/system-update), 2.3 GB | [ROCKNIX](https://rocknix.org/devices/anbernic/rg35xx-h/), [Knulli](https://github.com/knulli-cfw/distribution/releases/tag/20250813), [muOS (MustardOS)](https://muos.dev/devices), [Batocera](https://batocera.org/download), [MinUI](https://github.com/shauninman/MinUI), [GarlicOS 2](https://github.com/GarlicOS/bootloader_anbernic_rg35xxplus) (community), [Stock OS Mod (cbepx-me)](https://github.com/cbepx-me/Anbernic-H700-RG-xx-StockOS-Modification), [BaseOS](https://github.com/pvaibhav/BaseOS), [NextUI](https://github.com/LoveRetro/NextUI/releases/tag/v6.15.0), [REG-Linux](https://reglinux.org/download/) (testing), [RG OS](https://github.com/RGOS-CFW/RGOS), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) | no |
| [Anbernic RG35XX Plus](#anbernic-rg35xx-plus) | Allwinner H700 | Linux | 1.2.4 (inferred): type not stated, 2026-05-22, from the maker | none found | [ROCKNIX](https://rocknix.org/devices/anbernic/rg35xx-plus/), [Knulli](https://github.com/knulli-cfw/distribution/releases/tag/20250813), [muOS (MustardOS)](https://muos.dev/devices), [Batocera](https://batocera.org/download), [MinUI](https://github.com/shauninman/MinUI), [GarlicOS 2](https://github.com/GarlicOS/bootloader_anbernic_rg35xxplus) (community), [Stock OS Mod (cbepx-me)](https://github.com/cbepx-me/Anbernic-H700-RG-xx-StockOS-Modification), [BaseOS](https://github.com/pvaibhav/BaseOS), [NextUI](https://github.com/LoveRetro/NextUI/releases/tag/v6.15.0), [REG-Linux](https://reglinux.org/download/) (testing), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) | no |
| [Anbernic RG35XX Pro](#anbernic-rg35xx-pro) | Allwinner H700 | Linux | [1.0.5](https://anbernic.com/pages/system-update): full package, 2.3 GB, 2026-05-22, from the maker, link opens | [1.0.5](https://anbernic.com/pages/system-update), 2.3 GB | [ROCKNIX](https://rocknix.org/devices/anbernic/rg35xx-pro/), [Knulli](https://github.com/knulli-cfw/distribution/releases/tag/20250813), [muOS (MustardOS)](https://muos.dev/devices), [Batocera](https://batocera.org/download), [Stock OS Mod (cbepx-me)](https://github.com/cbepx-me/Anbernic-H700-RG-xx-StockOS-Modification), [BaseOS](https://github.com/pvaibhav/BaseOS), [MyMinUI](https://github.com/Turro75/MyMinUI) (testing), [NextUI](https://github.com/LoveRetro/NextUI/releases/tag/v6.15.0), [REG-Linux](https://reglinux.org/download/) (testing), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) | no |
| [Anbernic RG35XX SP](#anbernic-rg35xx-sp) | Allwinner H700 | Linux | [1.1.5](https://anbernic.com/pages/system-update): full package, 2.3 GB, 2026-05-22, from the maker, link opens | [1.1.5](https://anbernic.com/pages/system-update), 2.3 GB | [ROCKNIX](https://rocknix.org/devices/anbernic/rg35xx-sp/), [Knulli](https://github.com/knulli-cfw/distribution/releases/tag/20250813), [muOS (MustardOS)](https://muos.dev/devices), [Batocera](https://batocera.org/download), [MinUI](https://github.com/shauninman/MinUI), [GarlicOS 2](https://github.com/GarlicOS/bootloader_anbernic_rg35xxplus) (community), [Stock OS Mod (cbepx-me)](https://github.com/cbepx-me/Anbernic-H700-RG-xx-StockOS-Modification), [BaseOS](https://github.com/pvaibhav/BaseOS), [NextUI](https://github.com/LoveRetro/NextUI/releases/tag/v6.15.0), [REG-Linux](https://reglinux.org/download/) (testing), [SenkOS](https://github.com/HookedBehemoth/SenkOS), [ZyperOS](https://github.com/tarikbc/ZyperOS), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) | no |
| [Anbernic RG40XX H](#anbernic-rg40xx-h) | Allwinner H700 | Linux | [1.1.0](https://anbernic.com/pages/system-update): full package, 2.3 GB, 2026-05-21, from the maker, link opens | [1.1.0](https://anbernic.com/pages/system-update), 2.3 GB | [ROCKNIX](https://rocknix.org/devices/anbernic/rg40xx-h/), [Knulli](https://github.com/knulli-cfw/distribution/releases/tag/20250813), [muOS (MustardOS)](https://muos.dev/devices), [Batocera](https://batocera.org/download), [MinUI](https://github.com/shauninman/MinUI), [Stock OS Mod (cbepx-me)](https://github.com/cbepx-me/Anbernic-H700-RG-xx-StockOS-Modification), [BaseOS](https://github.com/pvaibhav/BaseOS), [NextUI](https://github.com/LoveRetro/NextUI/releases/tag/v6.15.0), [REG-Linux](https://reglinux.org/download/) (testing), [SenkOS](https://github.com/HookedBehemoth/SenkOS) (testing), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) | no |
| [Anbernic RG40XX V](#anbernic-rg40xx-v) | Allwinner H700 | Linux | [1.1.1](https://anbernic.com/pages/system-update): full package, 2.3 GB, 2026-05-21, from the maker, link opens | [1.1.1](https://anbernic.com/pages/system-update), 2.3 GB | [ROCKNIX](https://rocknix.org/devices/anbernic/rg40xx-v/), [Knulli](https://github.com/knulli-cfw/distribution/releases/tag/20250813), [muOS (MustardOS)](https://muos.dev/devices), [Batocera](https://batocera.org/download), [MinUI](https://github.com/shauninman/MinUI), [Stock OS Mod (cbepx-me)](https://github.com/cbepx-me/Anbernic-H700-RG-xx-StockOS-Modification), [BaseOS](https://github.com/pvaibhav/BaseOS), [NextUI](https://github.com/LoveRetro/NextUI/releases/tag/v6.15.0), [REG-Linux](https://reglinux.org/download/) (testing), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) | no |
| [Anbernic RG280H](#anbernic-rg280h) | Ingenic JZ4770 (inferred) | Linux | none found | none found | [Adam image](https://github.com/eduardofilo/RG350_adam_image/releases) (inferred) | no |
| [Anbernic RG280M](#anbernic-rg280m) | Ingenic JZ4770 | Linux | [version not stated](https://mega.nz/folder/4qMyTA5Y#HXijMss4SwZqg2bAIILzdw): full package, 985 MB, 2024-02-21 (file date), from the maker, link not checked | none found | [OpenDingux Beta](https://github.com/OpenDingux/buildroot/releases) (testing), [Adam image](https://github.com/eduardofilo/RG350_adam_image/releases) | no |
| [Anbernic RG280V](#anbernic-rg280v) | Ingenic JZ4770 | Linux | [version not stated](https://mega.nz/folder/4qMyTA5Y#HXijMss4SwZqg2bAIILzdw): full package, 985 MB, 2024-02-21 (file date), from the maker, link not checked | none found | [OpenDingux Beta](https://github.com/OpenDingux/buildroot/releases) (testing), [Adam image](https://github.com/eduardofilo/RG350_adam_image/releases), [Ingot](https://github.com/ptaru/ingot), [plumOS](https://github.com/game-de-it/plumOS-web) | no |
| [Anbernic RG300](#anbernic-rg300) | Ingenic JZ4760B | Linux | none found | none found | [RetroFW](https://github.com/retrofw/firmware/releases) | no |
| [Anbernic RG300X](#anbernic-rg300x) | Ingenic JZ4770 | Linux | [210720](https://anbernic.com/pages/system-update): full package, 3.1 GB, 2021-07-20, from the maker, link opens | [210720](https://anbernic.com/pages/system-update), 3.1 GB | [muOS (MustardOS)](https://muos.dev/devices) (testing), [OpenDingux Beta](https://github.com/OpenDingux/buildroot/releases) (testing), [Adam image](https://github.com/eduardofilo/RG350_adam_image/releases), [plumOS](https://github.com/game-de-it/plumOS-web) | no |
| [Anbernic RG350](#anbernic-rg350) | Ingenic JZ4770 | Linux | [version not stated](https://mega.nz/folder/pik0EBiA#0u6LBbqoA_vyAfNszNAS7w): full package, 1.21 GB, 2024-02-21 (file date), from the maker, link not checked | none found | [OpenDingux Beta](https://github.com/OpenDingux/buildroot/releases) (testing), [Adam image](https://github.com/eduardofilo/RG350_adam_image/releases), [ROGUE CFW](https://github.com/Ninoh-FOX/RG350-ROGUE-CFW/releases), [Ingot](https://github.com/ptaru/ingot), [plumOS](https://github.com/game-de-it/plumOS-web) | no |
| [Anbernic RG350M](#anbernic-rg350m) | Ingenic JZ4770 | Linux | [version not stated](https://we.tl/t-PYWjH1Ted2): full package, 3.97 GB, 2024-06-08 (file date), from the maker, link not checked | none found | [OpenDingux Beta](https://github.com/OpenDingux/buildroot/releases) (testing), [Adam image](https://github.com/eduardofilo/RG350_adam_image/releases), [ROGUE CFW](https://github.com/Ninoh-FOX/RG350-ROGUE-CFW/releases), [Ingot](https://github.com/ptaru/ingot), [plumOS](https://github.com/game-de-it/plumOS-web) | no |
| [Anbernic RG350P](#anbernic-rg350p) | Ingenic JZ4770 | Linux | [version not stated](https://we.tl/t-PYWjH1Ted2): full package, 3.97 GB, 2024-06-08 (file date), from the maker, link not checked | none found | [OpenDingux Beta](https://github.com/OpenDingux/buildroot/releases) (testing), [Adam image](https://github.com/eduardofilo/RG350_adam_image/releases), [ROGUE CFW](https://github.com/Ninoh-FOX/RG350-ROGUE-CFW/releases), [Ingot](https://github.com/ptaru/ingot) | no |
| [Anbernic RG351M](#anbernic-rg351m) | Rockchip RK3326 | Linux | [3.8.2](https://anbernic.com/pages/system-update): full package, 739 MB, 2023-10-14, from the maker, link opens | [3.8.2](https://anbernic.com/pages/system-update), 739 MB | [ROCKNIX](https://rocknix.org/devices/anbernic/rg351pmv/), [AmberELEC](https://github.com/AmberELEC/AmberELEC/releases/tag/20230203), [ArkOS](https://github.com/christianhaitian/arkos/wiki), [Batocera](https://batocera.org/download), [JELOS](https://github.com/JustEnoughLinuxOS/distribution), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624) | no |
| [Anbernic RG351MP](#anbernic-rg351mp) | Rockchip RK3326 | Linux | [version not stated](https://droix.net/knowledge-base/kb-dl/anbernic-rg351mp-stock-os-image/Unversioned/): full package, 2023-06-07 (file date), third party, link not checked | none found | [AmberELEC](https://github.com/AmberELEC/AmberELEC/releases/tag/20230203), [dArkOS](https://github.com/christianhaitian/dArkOS/releases), [ArkOS](https://github.com/christianhaitian/arkos/wiki), [Batocera](https://batocera.org/download) | no |
| [Anbernic RG351P](#anbernic-rg351p) | Rockchip RK3326 | Linux | [3.8.2](https://anbernic.com/pages/system-update): full package, 739 MB, 2023-10-14, from the maker, link opens | [3.8.2](https://anbernic.com/pages/system-update), 739 MB | [ROCKNIX](https://rocknix.org/devices/anbernic/rg351pmv/), [AmberELEC](https://github.com/AmberELEC/AmberELEC/releases/tag/20230203), [ArkOS](https://github.com/christianhaitian/arkos/wiki), [Batocera](https://batocera.org/download), [JELOS](https://github.com/JustEnoughLinuxOS/distribution), [MyMinUI](https://github.com/Turro75/MyMinUI), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624), [dArkMoss](https://github.com/spruceUI/dArkMoss) (testing), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) (testing) | no |
| [Anbernic RG351V](#anbernic-rg351v) | Rockchip RK3326 | Linux | [3.8.2](https://drive.google.com/drive/folders/1p_a635SBafhq08jCU7JFS9JZ3jSTW0xy): full package, 1.7 GB, 2023-03-04, from the maker, link opens | [3.8.2](https://drive.google.com/drive/folders/1p_a635SBafhq08jCU7JFS9JZ3jSTW0xy), 1.7 GB | [ROCKNIX](https://rocknix.org/devices/anbernic/rg351pmv/), [AmberELEC](https://github.com/AmberELEC/AmberELEC/releases/tag/20230203), [ArkOS](https://github.com/christianhaitian/arkos/wiki), [Batocera](https://batocera.org/download), [JELOS](https://github.com/JustEnoughLinuxOS/distribution), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624) | no |
| [Anbernic RG353M](#anbernic-rg353m) | Rockchip RK3566 | Android, Linux | [1.20](https://drive.google.com/file/d/1EH5bzLU1qnMRoVGyhQTGxCUbCOfbyINN/view): full package, 1.1 GB, from the maker, link opens<br>[20230403](https://drive.google.com/drive/folders/1qVCN_xsQGrvtZzhClBltbslQ86f8Yrji): full package, 2.3 GB, 2023-04-03, from the maker, link opens | [1.20](https://drive.google.com/file/d/1EH5bzLU1qnMRoVGyhQTGxCUbCOfbyINN/view), 1.1 GB<br>[20230403](https://drive.google.com/drive/folders/1qVCN_xsQGrvtZzhClBltbslQ86f8Yrji), 2.3 GB | [ROCKNIX](https://rocknix.org/devices/anbernic/rg353pmvvs/), [dArkOS](https://github.com/christianhaitian/dArkOS/releases), [ArkOS](https://github.com/christianhaitian/arkos/wiki), [AmberELEC](https://github.com/AmberELEC/AmberELEC-prerelease/releases) (testing), [Batocera](https://batocera.org/download), [GammaOS Core](https://github.com/TheGammaSqueeze/GammaOSCore/releases/tag/beta3) (testing), [GammaOS (RK3566)](https://github.com/TheGammaSqueeze/GammaOS-RK3566/releases/tag/GammaOS_v1.5.1_RG353_RGARC), [JELOS](https://github.com/JustEnoughLinuxOS/distribution), [MyMinUI](https://github.com/Turro75/MyMinUI), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624), [dArkMoss](https://github.com/spruceUI/dArkMoss) (testing), [plumOS](https://github.com/game-de-it/plumOS-web), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) (testing) | no |
| [Anbernic RG353P](#anbernic-rg353p) | Rockchip RK3566 | Android, Linux | [1.20](https://drive.google.com/file/d/1EH5bzLU1qnMRoVGyhQTGxCUbCOfbyINN/view): full package, 1.1 GB, from the maker, link opens<br>[20230403](https://drive.google.com/drive/folders/1qVCN_xsQGrvtZzhClBltbslQ86f8Yrji): full package, 2.3 GB, 2023-04-03, from the maker, link opens | [1.20](https://drive.google.com/file/d/1EH5bzLU1qnMRoVGyhQTGxCUbCOfbyINN/view), 1.1 GB<br>[20230403](https://drive.google.com/drive/folders/1qVCN_xsQGrvtZzhClBltbslQ86f8Yrji), 2.3 GB | [ROCKNIX](https://rocknix.org/devices/anbernic/rg353pmvvs/), [AmberELEC](https://github.com/AmberELEC/AmberELEC-prerelease/releases) (testing), [Batocera](https://batocera.org/download), [GammaOS Core](https://github.com/TheGammaSqueeze/GammaOSCore/releases/tag/beta3) (testing), [GammaOS (RK3566)](https://github.com/TheGammaSqueeze/GammaOS-RK3566/releases/tag/GammaOS_v1.5.1_RG353_RGARC), [JELOS](https://github.com/JustEnoughLinuxOS/distribution), [MyMinUI](https://github.com/Turro75/MyMinUI), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624) | no |
| [Anbernic RG353PS](#anbernic-rg353ps) | Rockchip RK3566 | Android, Linux | [20230403](https://drive.google.com/drive/folders/1qVCN_xsQGrvtZzhClBltbslQ86f8Yrji): full package, 2.3 GB, 2023-04-03, from the maker, link opens | [20230403](https://drive.google.com/drive/folders/1qVCN_xsQGrvtZzhClBltbslQ86f8Yrji), 2.3 GB | [ROCKNIX](https://rocknix.org/devices/anbernic/rg353pmvvs/) (inferred), [AmberELEC](https://github.com/AmberELEC/AmberELEC-prerelease/releases) (testing), [Batocera](https://batocera.org/download), [GammaOS Core](https://github.com/TheGammaSqueeze/GammaOSCore/releases/tag/beta3) (testing), [GammaOS-RK3566](https://github.com/TheGammaSqueeze/GammaOS-RK3566), [MyMinUI](https://github.com/Turro75/MyMinUI), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624) | no |
| [Anbernic RG353V](#anbernic-rg353v) | Rockchip RK3566 | Android, Linux | [1.20](https://drive.google.com/file/d/1EH5bzLU1qnMRoVGyhQTGxCUbCOfbyINN/view): full package, 1.1 GB, from the maker, link opens<br>[20230403](https://drive.google.com/drive/folders/1qVCN_xsQGrvtZzhClBltbslQ86f8Yrji): full package, 2.3 GB, 2023-04-03, from the maker, link opens | [1.20](https://drive.google.com/file/d/1EH5bzLU1qnMRoVGyhQTGxCUbCOfbyINN/view), 1.1 GB<br>[20230403](https://drive.google.com/drive/folders/1qVCN_xsQGrvtZzhClBltbslQ86f8Yrji), 2.3 GB | [ROCKNIX](https://rocknix.org/devices/anbernic/rg353pmvvs/), [dArkOS](https://github.com/christianhaitian/dArkOS/releases), [ArkOS](https://github.com/christianhaitian/arkos/wiki), [AmberELEC](https://github.com/AmberELEC/AmberELEC-prerelease/releases) (testing), [Batocera](https://batocera.org/download), [GammaOS Core](https://github.com/TheGammaSqueeze/GammaOSCore/releases/tag/beta3) (testing), [GammaOS (RK3566)](https://github.com/TheGammaSqueeze/GammaOS-RK3566/releases/tag/GammaOS_v1.5.1_RG353_RGARC), [JELOS](https://github.com/JustEnoughLinuxOS/distribution), [MyMinUI](https://github.com/Turro75/MyMinUI), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624), [plumOS](https://github.com/game-de-it/plumOS-web) | no |
| [Anbernic RG353VS](#anbernic-rg353vs) | Rockchip RK3566 | Android, Linux | [20230403](https://drive.google.com/drive/folders/1qVCN_xsQGrvtZzhClBltbslQ86f8Yrji): full package, 2.3 GB, 2023-04-03, from the maker, link opens | [20230403](https://drive.google.com/drive/folders/1qVCN_xsQGrvtZzhClBltbslQ86f8Yrji), 2.3 GB | [ROCKNIX](https://rocknix.org/devices/anbernic/rg353pmvvs/), [dArkOS](https://github.com/christianhaitian/dArkOS/releases) (inferred), [ArkOS](https://github.com/christianhaitian/arkos/wiki), [AmberELEC](https://github.com/AmberELEC/AmberELEC-prerelease/releases) (testing), [Batocera](https://batocera.org/download), [GammaOS Core](https://github.com/TheGammaSqueeze/GammaOSCore/releases/tag/beta3) (testing), [GammaOS-RK3566](https://github.com/TheGammaSqueeze/GammaOS-RK3566), [JELOS](https://github.com/JustEnoughLinuxOS/distribution), [MyMinUI](https://github.com/Turro75/MyMinUI), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624) | no |
| [Anbernic RG405M](#anbernic-rg405m) | Unisoc T618 | Android | 1.18 (inferred): only over the air or announced, no file found, from the maker | none found | [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.1.0-ANBERNICT618), [GammaOS (older, Android 12)](https://github.com/TheGammaSqueeze/GammaOS/releases/tag/GammaOS_v1.5.1), [GarlicOS 2](https://www.patreon.com/posts/garlicos-2-0-2-103615456) (testing) | no |
| [Anbernic RG405V](#anbernic-rg405v) | Unisoc T618 | Android | 1.23: only over the air or announced, no file found, third party | none found | [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.1.0-ANBERNICT618), [GammaOS (older, Android 12)](https://github.com/TheGammaSqueeze/GammaOS/releases/tag/GammaOS_v1.5.1), [GarlicOS 2](https://www.patreon.com/posts/garlicos-2-0-2-103615456) (testing) | no |
| [Anbernic RG406H](#anbernic-rg406h) | Unisoc T820 | Android | [1.39](https://drive.google.com/drive/folders/1RsQiAd9NoqiagaoYNUi9SuEkqeMbKHBg): update from 1.38, 150 MB, 2026-07-06 (file date), from the maker, link opens | [1.31](https://drive.google.com/file/d/1UVdcEFBBagm4Dmj28w8tyiQuGFyVhXAk), 3.0 GB, third party | [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.2.0-ANBERNIC406H), [rgslide-linux](https://github.com/crisazas/rgslide-linux) (testing) | no |
| [Anbernic RG406V](#anbernic-rg406v) | Unisoc T820 | Android | [1.30](https://drive.google.com/drive/folders/1Q7yNeVRJXeCoy2_bTgJazDbpVlqVMCR7): update from 1.29, 140 MB, 2026-07-06 (file date), from the maker, link opens | [1.24](https://drive.google.com/file/d/10ivdlP5CsVInWOa66RpjjCxLI38Lo1-2), 3.5 GB, third party | [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.2.0-ANBERNIC406V) | no |
| [Anbernic RG476H](#anbernic-rg476h) | Unisoc T820 | Android | [1.53](https://drive.google.com/drive/folders/1aZich4oO4wF96t8fWVHS10fog3YFaYY9): update from 1.52, 67 MB, 2026-07-03 (file date), from the maker, link opens | [1.52](https://drive.google.com/file/d/1IKqne9SkjVwHpeS-LMyrDfELTW7vb4N_), 3.0 GB, third party | [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.2.0-ANBERNICRG476H), [rgslide-linux](https://github.com/crisazas/rgslide-linux) (testing) | no |
| [Anbernic RG477M](#anbernic-rg477m) | MediaTek Dimensity 8300 | Android | [1.32](https://we.tl/t-pn982LPWbqH2s6hO): update from 1.30, 2026-05-29 (file date), from the maker, link not checked | [1.30](https://github.com/TheGammaSqueeze/Anbernic_RG477M_Unbricker/releases), 4.0 GB, third party | [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.2.1-ANBERNICRG477M) | no |
| [Anbernic RG477V](#anbernic-rg477v) | MediaTek Dimensity 8300 | Android | [1.39](https://we.tl/t-Mmn9KX7oK8cjNrB4): update from 1.38, 2026-05-29 (file date), from the maker, link not checked | [1.34](https://github.com/TheGammaSqueeze/Anbernic_RG477V_Unbricker/releases), 3.9 GB, third party | [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.2.1-ANBERNICRG477V) | no |
| [Anbernic RG503](#anbernic-rg503) | Rockchip RK3566 | Android, Linux | [20221102](https://drive.google.com/drive/folders/1YC-sQ43j3Y55vP8H_mQz3RrWOwHtmw_H): full package, 2.3 GB, 2022-11-02, from the maker, link opens | [20221102](https://drive.google.com/drive/folders/1YC-sQ43j3Y55vP8H_mQz3RrWOwHtmw_H), 2.3 GB | [ROCKNIX](https://rocknix.org/devices/anbernic/rg503/), [dArkOS](https://github.com/christianhaitian/dArkOS/releases), [ArkOS](https://github.com/christianhaitian/arkos/wiki), [AmberELEC](https://github.com/AmberELEC/AmberELEC-prerelease/releases) (testing), [Batocera](https://batocera.org/download), [GammaOS Core](https://github.com/TheGammaSqueeze/GammaOSCore/releases/tag/beta3) (testing), [JELOS](https://github.com/JustEnoughLinuxOS/distribution), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624), [plumOS](https://github.com/game-de-it/plumOS-web) | no |
| [Anbernic RG505](#anbernic-rg505) | Unisoc T618 | Android | [1.22](https://drive.google.com/file/d/1D43MvuMAaji2mHYk-vb3H8UwkcCB9Vgs): update only, 94 MB, from the maker, link opens | none found | [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.1.0-ANBERNICT618), [GammaOS (older, Android 12)](https://github.com/TheGammaSqueeze/GammaOS/releases/tag/GammaOS_v1.5.1) | no |
| [Anbernic RG552](#anbernic-rg552) | Rockchip RK3399 | Android, Linux | [11](https://go.droix.co.uk/RG552-ANDROID-11): type not stated, 2022-04-08, third party, link refused our check<br>[20211209](https://drive.google.com/file/d/1am77YLSSbsF4nPVG5LOUGtjNbn1FgeML/view): full package, 1.5 GB, 2021-12-09, from the maker, link opens | [20211209](https://drive.google.com/file/d/1am77YLSSbsF4nPVG5LOUGtjNbn1FgeML/view), 1.5 GB | [ROCKNIX](https://rocknix.org/devices/anbernic/rg552/), [AmberELEC](https://github.com/AmberELEC/AmberELEC/releases/tag/20230203), [Batocera](https://batocera.org/download), [JELOS](https://github.com/JustEnoughLinuxOS/distribution), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624) | no |
| [Anbernic RG556](#anbernic-rg556) | Unisoc T820 | Android | [1.16](https://drive.google.com/drive/folders/1ZoalMCCm5k-JSxGYKA3lYQATtyfmPJVL): update from 1.15, 147 MB, 2026-07-06 (file date), from the maker, link opens | [1.11](https://drive.google.com/file/d/1hYuUPBTHAghZXXVt5urnAhJP-_vofg3K), 3.4 GB, third party | [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.2.0-ANBERNICRG556) | no |
| [Anbernic RG557](#anbernic-rg557) | MediaTek Dimensity 8300 | Android | [1.28](https://drive.google.com/drive/folders/1WnpXiN01LbPYSNTo13fMoAetV8saBH0Z): update from 1.25, 70 MB, 2026-06-09 (file date), from the maker, link opens | [1.26](https://github.com/TheGammaSqueeze/Anbernic_RG557_Unbricker/releases), 3.7 GB, third party | [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.2.1-ANBERNICRG557) | no |
| [Anbernic RG 35](#anbernic-rg-35) | Rockchip RK3326 | Linux | [1.0.0](https://anbernic.com/pages/system-update): full package, 1.84 GB, 2026-09-02 (file date), from the maker, link not checked | none found | [AmberELEC](https://github.com/AmberELEC/AmberELEC-prerelease/releases) (testing) | no |
| [Anbernic RG 47G1](#anbernic-rg-47g1) | Qualcomm Snapdragon G1 Gen 2 | Android | none found | none found | [Batocera](https://batocera.org/download) | no |
| [Anbernic RG 55G1](#anbernic-rg-55g1) | Qualcomm Snapdragon G1 Gen 2 | Android, Linux | none found | none found | [ROCKNIX](https://rocknix.org/devices/), [Batocera](https://batocera.org/download) | no |
| [Anbernic RG ARC-D](#anbernic-rg-arc-d) | Rockchip RK3566 | Android, Linux | [V12](https://we.tl/t-aLk1XNWImd): full package, 2.42 GB, 2024-01-20, from the maker, link not checked<br>[version not stated](https://drive.google.com/drive/folders/1jCLkn8B6eU3BmsLne9vEdIC-yyRkBTZ7): full package, 3.6 GB, 2023-11-10 (file date), from the maker, link opens | [version not stated](https://drive.google.com/drive/folders/1jCLkn8B6eU3BmsLne9vEdIC-yyRkBTZ7), 3.6 GB | [ROCKNIX](https://rocknix.org/devices/anbernic/rgarc/), [Batocera](https://batocera.org/download), [GammaOS Core](https://github.com/TheGammaSqueeze/GammaOSCore/releases/tag/beta3) (testing), [GammaOS (RK3566)](https://github.com/TheGammaSqueeze/GammaOS-RK3566/releases/tag/GammaOS_v1.5.1_RG353_RGARC), [MustardOS (muOS)](https://muos.dev/installation) (testing), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624) | no |
| [Anbernic RG ARC-S](#anbernic-rg-arc-s) | Rockchip RK3566 | Android, Linux | [V12](https://we.tl/t-aLk1XNWImd): full package, 2.42 GB, 2024-01-20, from the maker, link not checked | none found | [ROCKNIX](https://rocknix.org/devices/anbernic/rgarc/), [Batocera](https://batocera.org/download), [Knulli](https://knulli.org/devices/anbernic/rg-arc-s/) (testing) (inferred), [GammaOS Core](https://github.com/TheGammaSqueeze/GammaOSCore/releases/tag/beta3) (testing), [GammaOS-RK3566](https://github.com/TheGammaSqueeze/GammaOS-RK3566), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624) | no |
| [Anbernic RG Cube](#anbernic-rg-cube) | Unisoc T820 | Android | [1.16](https://drive.google.com/file/d/1ICDUJ5ZRYxZN1FQ2Ls87qX5cdkKM_HvE): update from 1.15, 177 MB, 2025-08-07 (file date), from the maker, link opens | [1.10](https://github.com/TheGammaSqueeze/Bootloader_Unlock_Anbernic_T820), 3.4 GB, third party | [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.2.0-ANBERNICRGCUBE), [Linux for RG Cube](https://github.com/SuperOptimizer/cube) (testing) | no |
| [Anbernic RG CubeXX](#anbernic-rg-cubexx) | Allwinner H700 | Linux | [1.0.7](https://anbernic.com/pages/system-update): full package, 2.3 GB, 2026-05-25, from the maker, link opens | [1.0.7](https://anbernic.com/pages/system-update), 2.3 GB | [ROCKNIX](https://rocknix.org/devices/anbernic/rg-cubexx/), [Knulli](https://github.com/knulli-cfw/distribution/releases/tag/20250813), [muOS (MustardOS)](https://muos.dev/devices), [Batocera](https://batocera.org/download), [MinUI](https://github.com/shauninman/MinUI), [Stock OS Mod (cbepx-me)](https://github.com/cbepx-me/Anbernic-H700-RG-xx-StockOS-Modification), [BaseOS](https://github.com/pvaibhav/BaseOS), [NextUI](https://github.com/LoveRetro/NextUI/releases/tag/v6.15.0), [REG-Linux](https://reglinux.org/download/) (testing), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) | no |
| [Anbernic RG DDS](#anbernic-rg-dds) | Qualcomm Snapdragon G2 Gen 2 | Android, Linux | 1.6.27 (inferred): only over the air or announced, no file found, 599 MB, 2026-12-18, from the maker | none found | [ROCKNIX](https://rocknix.org/devices/) (testing), [Batocera](https://batocera.org/download) (testing), [GammaOS Nano](https://github.com/TheGammaSqueeze/GammaOSNext/releases) (testing) | no |
| [Anbernic RG DS](#anbernic-rg-ds) | Rockchip RK3568 | Android, Linux | [1.18](https://we.tl/t-sstPjQA1Ptgo5edO): type not stated, 2026-05-21 (file date), from the maker, link not checked<br>[Linux 1.1](https://drive.google.com/drive/folders/13bdmmtoWmKKhLcS5mec9pdPwrszaQBvh): full package, 1.7 GB, 2026-10-09 (file date), from the maker, link opens | [1.15](https://drive.google.com/drive/folders/1DaRLa3v98xs3KeBsLeYeLH8mTVNL3twt), 5.0 GB<br>[Linux 1.1](https://drive.google.com/drive/folders/13bdmmtoWmKKhLcS5mec9pdPwrszaQBvh), 1.7 GB | [GammaOS Nano](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v1.4.4-ANBERNICRGDS), [ROCKNIX](https://github.com/ROCKNIX/distribution/tree/next/projects/ROCKNIX/devices/RK3566), [BananaOS](https://github.com/Bananalinux/BananaLinux), [Batocera](https://batocera.org/download), [REG-Linux](https://reglinux.org/download/), [RG DS Core (CORE OS)](https://github.com/kleinrein/rgds-core), [plumOS](https://github.com/game-de-it/plumOS-web) | no |
| [Anbernic RG DS Plus](#anbernic-rg-ds-plus) | Rockchip RK3568 | Android, Linux | [Linux 1.2](https://drive.google.com/file/d/1uu7Mjh27o7Ar8ldetILNk7C8VhEQAJkh): full package, 1.2 GB, 2026-11-11 (file date), from the maker, link opens | [Linux 1.2](https://drive.google.com/file/d/1uu7Mjh27o7Ar8ldetILNk7C8VhEQAJkh), 1.2 GB | [GammaOS Nano](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v1.4.4-ANBERNICRGDSPLUS), [ROCKNIX](https://github.com/ROCKNIX/distribution/tree/next/projects/ROCKNIX/devices/RK3566), [BananaOS](https://github.com/Bananalinux/BananaLinux), [Batocera](https://batocera.org/download), [DEDICATED OS](https://github.com/dedicated-os), [RG DS Core (CORE OS)](https://github.com/kleinrein/rgds-core), [nibOS](https://github.com/abradburne/nibos) (testing) | no |
| [Anbernic RG Nano](#anbernic-rg-nano) | Allwinner V3s | Linux | [1.0.1](https://droix.net/knowledge-base/kb-dl/rg-nano-firmware/Unversioned/): update only, 2023-06-29 (file date), third party, link not checked | none found | [FunKey-OS (DrUm78)](https://github.com/DrUm78/FunKey-OS/releases) | no |
| [Anbernic RG Rotate](#anbernic-rg-rotate) | Unisoc T618 | Android | [1.44](https://drive.google.com/drive/folders/1ycpwWTvehxPnAQ5VKle7MBrny9yS3fNC): update from 1.43, 24 MB, 2026-06-20 (file date), from the maker, link opens | none found | [GammaOS Nano](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v1.4.1-ANBERNICRGROTATE) | no |
| [Anbernic RG Slide](#anbernic-rg-slide) | Unisoc T820 | Android | [1.50](https://drive.google.com/drive/folders/1gq_ZrIl_wP98dgVNIqRqqOFKswgJoW72): update from 1.49, 69 MB, 2026-07-03 (file date), from the maker, link opens | [1.46](https://drive.google.com/file/d/1cyom-UX0uiVYRq8MovFcDb8nRYm_68nb), 3.1 GB, third party | [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.2.0-ANBERNICRGSLIDE), [rgslide-linux](https://github.com/crisazas/rgslide-linux) | no |
| [Anbernic RG SP](#anbernic-rg-sp) | Allwinner H700 | Linux | [1.0.1](https://anbernic.com/pages/system-update): full package, 2.3 GB, 2026-06-24, from the maker, link opens | [1.0.1](https://anbernic.com/pages/system-update), 2.3 GB | [ROCKNIX](https://github.com/ROCKNIX/distribution/releases/latest) (inferred), [muOS (MustardOS)](https://muos.dev/devices), [Batocera](https://batocera.org/download), [Stock OS Mod (cbepx-me)](https://github.com/cbepx-me/Anbernic-H700-RG-xx-StockOS-Modification), [BaseOS](https://github.com/pvaibhav/BaseOS), [NextUI](https://github.com/LoveRetro/NextUI/releases/tag/v6.15.0), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) | no |
| [Anbernic RG Vita](#anbernic-rg-vita) | Unisoc T618 (sources disagree) | Android | none found | none found | [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v1.3.1-ANBERNICRGVITA) | no |
| [Anbernic RG Vita Pro](#anbernic-rg-vita-pro) | Rockchip RK3576 | Android, Linux | [1.15](https://drive.google.com/drive/folders/11_q7ORVDi4dU9qAt5Z5VEuNQ62GtPL3j): update from 1.14, 161 MB, 2026-08-03 (file date), from the maker, link opens<br>[Linux 1.0.1](https://drive.google.com/drive/folders/1T8UvUaV_BhT-MOrRKykgDDUvwd8Dkne-): full package, 2.3 GB, 2026-06-15 (file date), from the maker, link opens | [Linux 1.0.1](https://drive.google.com/drive/folders/1T8UvUaV_BhT-MOrRKykgDDUvwd8Dkne-), 2.3 GB | [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v1.3.0-ANBERNICRGVITAPRO), [ROCKNIX](https://github.com/ROCKNIX/distribution/tree/next/projects/ROCKNIX/devices/RK3576), [muOS](https://muos.dev/devices), [Batocera](https://batocera.org/download), [REG-Linux](https://reglinux.org/download/) | no |

### AYANEO

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [AYANEO Pocket ACE](#ayaneo-pocket-ace) | Qualcomm Snapdragon G3x Gen 2 (SM8550 family) | Android, Linux | [20250430](https://drive.google.com/file/d/1A9fMI2brf9LlzVbW_14jY10fJflleiNX): full package, 3.8 GB, 2025-04-30 (file date), from the maker, link opens | [20250430](https://drive.google.com/file/d/1A9fMI2brf9LlzVbW_14jY10fJflleiNX), 3.8 GB | [ROCKNIX](https://rocknix.org/devices/ayaneo/pocket-ace/), [Batocera](https://batocera.org/download), [Armada OS](https://armadaos.dev/devices/supported-devices/), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya) | no |
| [AYANEO Pocket Air](#ayaneo-pocket-air) | MediaTek Dimensity 1200 | Android | [20231103](https://drive.google.com/file/d/1adbVj2SimNK_TFjA2ShnNrJ4wQOFJ_X2): full package, 6.8 GB, 2023-11-03 (file date), from the maker, link opens | [20231103](https://drive.google.com/file/d/1adbVj2SimNK_TFjA2ShnNrJ4wQOFJ_X2), 6.8 GB | none found | no |
| [AYANEO Pocket Air Mini](#ayaneo-pocket-air-mini) | MediaTek Helio G90T | Android | [20260716](https://drive.google.com/file/d/1d0a3DzwPvivaMnfEgmrCqJDvRMv3Mdxk): full package, 1.1 GB, 2026-07-16 (file date), from the maker, link opens | [20260716](https://drive.google.com/file/d/1d0a3DzwPvivaMnfEgmrCqJDvRMv3Mdxk), 1.1 GB | [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v1.3.1-AYANEOPOCKETAIRMINI) | no |
| [AYANEO Pocket DMG](#ayaneo-pocket-dmg) | Qualcomm Snapdragon G3x Gen 2 (SM8550 family) | Android, Linux | [20250708](https://drive.google.com/file/d/1Ht__IwHiVz3kZRyQKgtcq3HgR9UaulXY): full package, 3.3 GB, 2025-07-08 (file date), from the maker, link opens | [20250708](https://drive.google.com/file/d/1Ht__IwHiVz3kZRyQKgtcq3HgR9UaulXY), 3.3 GB | [ROCKNIX](https://rocknix.org/devices/ayaneo/pocket-dmg/), [Batocera](https://batocera.org/download), [Armada OS](https://armadaos.dev/devices/supported-devices/), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya) | no |
| [AYANEO Pocket DS](#ayaneo-pocket-ds) | Qualcomm Snapdragon G3x Gen 2 (SM8550 family) | Android, Linux | [20261104_140344](https://drive.google.com/file/d/1vt7G7Sv6k9IWRa8254ZMcYkxomITNRyP): full package, 3.3 GB, 2026-11-04 (file date), from the maker, link opens | [20261104_140344](https://drive.google.com/file/d/1vt7G7Sv6k9IWRa8254ZMcYkxomITNRyP), 3.3 GB | [ROCKNIX](https://rocknix.org/devices/ayaneo/pocket-ds/), [Batocera](https://batocera.org/download), [Armada OS](https://armadaos.dev/devices/supported-devices/), [LineageOS 24 (unofficial)](https://github.com/Nolar-Hack/Ayaneo-PocketDS-Lineage-Releases/releases) (community), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya) | no |
| [AYANEO Pocket EVO](#ayaneo-pocket-evo) | Qualcomm Snapdragon G3x Gen 2 (SM8550 family) | Android, Linux | [20250430](https://drive.google.com/file/d/1jOTOmZx_3DhKVOqw2aWDfCs5429WUEz1): type not stated, 3.3 GB, 2025-04-30 (file date), from the maker, link opens | [20241121](https://drive.google.com/file/d/1Q5AgITTnz_9noGK6dRSgs8JmNh4tPgNI), 2.4 GB | [ROCKNIX](https://rocknix.org/devices/ayaneo/pocket-evo/), [Batocera](https://batocera.org/download), [Armada OS](https://armadaos.dev/devices/supported-devices/), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya) | no |
| [AYANEO Pocket Micro](#ayaneo-pocket-micro) | MediaTek Helio G99 | Android | [20241120](https://drive.google.com/file/d/1KPpVTWkue0KbxrzvCuRpUPOFeTn5LWHI): full package, 1.7 GB, 2024-11-20 (file date), from the maker, link opens | [20241120](https://drive.google.com/file/d/1KPpVTWkue0KbxrzvCuRpUPOFeTn5LWHI), 1.7 GB | [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.0.0-AYANEOPOCKETMICRO) | no |
| [AYANEO Pocket Micro 2](#ayaneo-pocket-micro-2) | Qualcomm Snapdragon 865 class (reported as Snapdragon 865) | Android, Linux | [202610271814](https://drive.google.com/file/d/1q5KkZVSYOGRwPj9yn1A4FZgKqgIaR6Ay): full package, 1.5 GB, 2026-10-27 (file date), from the maker, link opens | [202610271814](https://drive.google.com/file/d/1q5KkZVSYOGRwPj9yn1A4FZgKqgIaR6Ay), 1.5 GB | [Armada OS](https://armadaos.dev/devices/supported-devices/), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya) | no |
| [AYANEO Pocket Micro Classic](#ayaneo-pocket-micro-classic) | MediaTek Helio G99 | Android | [20250924](https://drive.google.com/drive/folders/1W17F-vdO2YpnLqCOC41xdh5L1jPQFlXz): full package, 1.6 GB, 2025-09-24 (file date), from the maker, link opens | [20250924](https://drive.google.com/drive/folders/1W17F-vdO2YpnLqCOC41xdh5L1jPQFlXz), 1.6 GB | none found | no |
| [AYANEO Pocket PLAY](#ayaneo-pocket-play) | MediaTek Dimensity 9300 | Android | none found | none found | none found | no |
| [AYANEO Pocket S2 / S2 Pro](#ayaneo-pocket-s2) | Qualcomm Snapdragon G3 Gen 3 (SM8650 family) | Android, Linux | [20250829.1303](https://drive.google.com/file/d/17baiGM0yKhmKpaEfE9DAmBjA7cuPfomZ): full package, 3.9 GB, 2025-08-29 (file date), from the maker, link opens | [20250829.1303](https://drive.google.com/file/d/17baiGM0yKhmKpaEfE9DAmBjA7cuPfomZ), 3.9 GB | [ROCKNIX](https://rocknix.org/devices/ayaneo/pocket-s2/), [Batocera](https://batocera.org/download), [Armada OS](https://armadaos.dev/devices/supported-devices/), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya) | no |
| [AYANEO Pocket S (1K and 2K)](#ayaneo-pocket-s) | Qualcomm Snapdragon G3x Gen 2 (SM8550 family) | Android, Linux | [20241210](https://drive.google.com/file/d/1AUEiE-rv2XPMM7Kt6tNoeusTATUH6Pur): type not stated, 1.9 GB, 2024-12-10 (file date), from the maker, link opens | [20240705.100451](https://drive.google.com/drive/folders/1aweUpw-I7ArQomfQHXFlBR8McHIqlQwz), 2.3 GB | [ROCKNIX](https://github.com/ROCKNIX/distribution/releases/tag/20261202), [Batocera](https://batocera.org/download), [Armada OS](https://armadaos.dev/devices/supported-devices/), [Arch Linux ARM image (alarm-aps)](https://github.com/sunflower2333/alarm-aps/releases) (community), [REG-Linux](https://reglinux.org/download/), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya) | no |
| [AYANEO Pocket S Mini](#ayaneo-pocket-s-mini) | Qualcomm Snapdragon G3x Gen 2 (SM8550 family) | Android, Linux | [20260124.082451](https://drive.google.com/file/d/1U309ovHXi_FAKM75za-zU6pF-TbEWPp4): full package, 3.9 GB, 2026-01-24 (file date), from the maker, link opens | [20260124.082451](https://drive.google.com/file/d/1U309ovHXi_FAKM75za-zU6pF-TbEWPp4), 3.9 GB | [ROCKNIX](https://github.com/ROCKNIX/distribution/releases/tag/20261202), [Batocera](https://batocera.org/download) | no |
| [AYANEO Pocket VERT](#ayaneo-pocket-vert) | Qualcomm Snapdragon 8+ Gen 1 | Android | [20261209](https://pan.baidu.com/s/12iqNbzclqZA_Cx9y-iS14Q?pwd=jsw4): full package, 2026-12-09 (file date), from the maker, link not checked | none found | none found | no |

### AYN

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [AYN Loki Zero](#ayn-loki-zero) | AMD (x86-64) | Linux | none found | none found | [Batocera (x86-64 image)](https://batocera.org/download), [JELOS](https://github.com/JustEnoughLinuxOS/distribution), [ROCKNIX](https://github.com/ROCKNIX/distribution/releases/tag/20261202) (testing), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624) | no |
| [AYN Odin 2](#ayn-odin-2) | Qualcomm Snapdragon 8 Gen 2 (QCS8550) | Android, Linux | 1.0.0.387: only over the air or announced, no file found, 2025-09-10, from the maker | none found | [LineageOS (official)](https://wiki.lineageos.org/devices/odin2/), [ROCKNIX](https://rocknix.org/devices/ayn/odin2/), [Batocera](https://batocera.org/download), [Armada OS](https://armadaos.dev/devices/supported-devices/), [Armbian (community board file)](https://github.com/armbian/build/blob/main/config/boards/ayn-odin2.csc) (community), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya), [pocknix-os](https://github.com/shuuri-labs/pocknix-os) | official (`odin2`) |
| [AYN Odin 2 Mini](#ayn-odin-2-mini) | Qualcomm Snapdragon 8 Gen 2 (QCS8550) | Android, Linux | none found | none found | [LineageOS (official)](https://wiki.lineageos.org/devices/odin2mini/), [ROCKNIX](https://rocknix.org/devices/ayn/odin2mini/), [Batocera](https://batocera.org/download), [Armada OS](https://armadaos.dev/devices/supported-devices/), [Armbian (community board file)](https://github.com/armbian/build/blob/main/config/boards/ayn-odin2mini.csc) (community), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya), [pocknix-os](https://github.com/shuuri-labs/pocknix-os) | official (`odin2mini`) |
| [AYN Odin 2 Portal](#ayn-odin-2-portal) | Qualcomm Snapdragon 8 Gen 2 (QCS8550) | Android, Linux | 1.0.0.452: only over the air or announced, no file found, 2026-08-27, from the maker | none found | [LineageOS (official)](https://wiki.lineageos.org/devices/odin2portal/), [ROCKNIX](https://rocknix.org/devices/ayn/odin2portal/), [Batocera](https://batocera.org/download), [Armada OS](https://armadaos.dev/devices/supported-devices/), [Armbian (community board file)](https://github.com/armbian/build/blob/main/config/boards/ayn-odin2portal.csc) (community), [REG-Linux](https://reglinux.org/download/) (testing), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya), [pocknix-os](https://github.com/shuuri-labs/pocknix-os) | official (`odin2portal`) |
| [AYN Odin 3](#ayn-odin-3) | Qualcomm Snapdragon 8 Elite (CQ8725S) | Android, Linux | 1.0.0.187: only over the air or announced, no file found, 2026-06-17, from the maker | none found | [LineageOS (official)](https://wiki.lineageos.org/devices/odin3/), [ROCKNIX](https://rocknix.org/devices/ayn/odin3/), [Batocera](https://batocera.org/download), [Armada OS](https://armadaos.dev/devices/supported-devices/), [Armbian (community board file)](https://github.com/armbian/build/blob/main/config/boards/ayn-odin3.csc) (community), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya), [pocknix-os](https://github.com/shuuri-labs/pocknix-os) (testing) | official (`odin3`) |
| [AYN Odin 3 Portal](#ayn-odin-3-portal) | Qualcomm Dragonwing Q-8750 (CQ8725S) | Android, Linux | 1.0.0.259 (inferred): only over the air or announced, no file found, 2026-12-02, third party | none found | [LineageOS (official)](https://wiki.lineageos.org/devices/odin3portal/), [Batocera](https://batocera.org/download), [Armada OS](https://armadaos.dev/devices/supported-devices/) | official (`odin3portal`) |
| [AYN Odin (Base / Pro / 256)](#ayn-odin) | Qualcomm Snapdragon 845 (SDM845) | Android, Linux | [M0 (no version given)](https://drive.google.com/file/d/1GYJnVKNES_zY3R0jH1d3ijPla8FNUtH9): full package, 1.2 GB, from the maker, link opens | [M0 (no version given)](https://drive.google.com/file/d/1GYJnVKNES_zY3R0jH1d3ijPla8FNUtH9), 1.2 GB | [LineageOS (official)](https://wiki.lineageos.org/devices/odin_m0/), [LineageOS (official), M2 boards](https://wiki.lineageos.org/devices/odin_m2/), [ROCKNIX](https://github.com/ROCKNIX/distribution/releases/tag/20261202), [Batocera](https://batocera.org/download) | official (`odin_m0`) |
| [AYN Odin Lite](#ayn-odin-lite) | MediaTek Dimensity 900 | Android | [M0 (no version given)](https://drive.google.com/file/d/1IwWccuTPH4dKaoPr5nq5Q_jS3s6v8E2h): full package, 2.1 GB, from the maker, link opens | [M0 (no version given)](https://drive.google.com/file/d/1IwWccuTPH4dKaoPr5nq5Q_jS3s6v8E2h), 2.1 GB | none found | no |
| [AYN Thor (Base / Pro / Max)](#ayn-thor) | Qualcomm Snapdragon 8 Gen 2 (QCS8550) | Android, Linux | [1.0.0.492](https://drive.google.com/file/d/1kG1099dGDLEK4edC9TIyNgSujbUiWfGj): full package, 1.8 GB, 2026-12-16, from the maker, link opens | [1.0.0.492](https://drive.google.com/file/d/1kG1099dGDLEK4edC9TIyNgSujbUiWfGj), 1.8 GB | [LineageOS (official)](https://wiki.lineageos.org/devices/odin2thor/), [ROCKNIX](https://rocknix.org/devices/ayn/thor-sm8550/), [Batocera](https://batocera.org/download), [Armada OS](https://armadaos.dev/devices/supported-devices/), [Armbian (community board file)](https://github.com/armbian/build/blob/main/config/boards/ayn-thor.csc) (community), [Thor OS](https://aynthoros.github.io/) (community), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya), [pocknix-os](https://github.com/shuuri-labs/pocknix-os) (testing) | official (`odin2thor`) |
| [AYN Thor Lite](#ayn-thor-lite) | Qualcomm Snapdragon 865 (SM8250) | Android, Linux | none found | none found | [ROCKNIX](https://github.com/ROCKNIX/distribution/releases/tag/20261202), [Batocera](https://batocera.org/download), [Armada OS](https://armadaos.dev/devices/supported-devices/), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya) | no |

### BatleXP

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [BatleXP G350](#batlexp-g350) | Rockchip RK3326 | Linux | none found | none found | [Knulli](https://github.com/knulli-cfw/knulli-linux/releases/tag/20260511), [MustardOS (muOS)](https://github.com/MustardOS/release/releases/tag/2612_SUPERNOVA), [dArkOS](https://github.com/christianhaitian/dArkOS), [Batocera](https://batocera.org/download), [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [dArkMoss](https://github.com/spruceUI/dArkMoss) (testing), [PAN4ELEC](https://github.com/Kegg1701/P4ELEC) (community), [ROCKNIX](https://github.com/ROCKNIX/distribution/releases) (inferred), [AmberELEC](https://github.com/AmberELEC/AmberELEC) (testing), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624), [ZyperOS](https://github.com/tarikbc/ZyperOS), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) | no |

### BittBoy

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [PocketGo](#bittboy-pocketgo) | Allwinner F1C100s | Linux | none found | none found | [MiyooCFW](https://github.com/TriForceX/MiyooCFW) | no |
| [PocketGo 2](#bittboy-pocketgo-2) | Ingenic JZ4770 (inferred) | Linux | [miyoo_clean_image_12_15_2019-2](https://rs97.bitgala.xyz/Pocketgo%202/firmware/miyoo_clean_image_12_15_2019-2.7z): full package, 2019-12-15 (file date), third party, link **dead** | none found | [ROGUE CFW](https://github.com/Ninoh-FOX/POCKETGO2_ROGUE_CFW), [Adam image](https://github.com/eduardofilo/RG350_adam_image) | no |

### Data Frog

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [Data Frog SF2000](#data-frog-sf2000) | HCSEMI B210 (MIPS) | Other | [1.71](https://github.com/Dteyn/Datafrog_SF2000_Vanilla/releases/tag/v1.71): full package, 129 MB, 2023-10-13 (file date), third party, link opens | [1.71](https://github.com/Dteyn/Datafrog_SF2000_Vanilla/releases/tag/v1.71), 129 MB, third party | [multicore](https://github.com/madcock/sf2000_multicore_cores) (community), [FrogUI](https://github.com/tzubertowski/FrogUI) (community) | no |

### FunKey Project

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [FunKey S](#funkey-s) | Allwinner V3s | Linux | [2.3.0](https://github.com/FunKey-Project/FunKey-OS/releases/download/FunKey-OS-2.3.0/FunKey-sdcard-2.3.0.img): full package, 337 MB, 2021-06-25, from the maker, link opens | [2.3.0](https://github.com/FunKey-Project/FunKey-OS/releases/download/FunKey-OS-2.3.0/FunKey-sdcard-2.3.0.img), 337 MB | [FunKey-OS (DrUm78)](https://github.com/DrUm78/FunKey-OS) (community) | no |

### Game Consoles Worldwide

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [GCW Zero](#gcw-zero) | Ingenic JZ4770 | Linux | 20140820: type not stated, 2014-08-20 (file date), third party | none found | [OpenDingux Beta 2022-09-22](https://github.com/OpenDingux/buildroot/releases/tag/od-2022.09.22), [Adam image](https://github.com/eduardofilo/RG350_adam_image) | no |

### GameForce

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [GameForce Ace](#gameforce-ace) | Rockchip RK3588S | Android, Linux | none found | none found | [ROCKNIX](https://rocknix.org/devices/gameforce/gameforce-ace/), [Batocera](https://batocera.org/download), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624), [Arch Linux with Phosh](https://github.com/darkvoxels/Gameforce-Ace-Arch-Linux-with-Phosh-Mobile) (community), [JELOS](https://github.com/JustEnoughLinuxOS/distribution), [REG-Linux](https://reglinux.org/download/) | no |
| [GameForce Chi](#gameforce-chi) | Rockchip RK3326 | Android, Linux | none found | none found | [ArkOS (archived, replaced by dArkOS)](https://github.com/christianhaitian/arkos/wiki), [Batocera](https://batocera.org/download), [LineageOS 18.1 (unofficial copy)](https://archive.org/details/lineage-18.1-20210903-gameforce) (community), [EmuELEC](https://github.com/EmuELEC/EmuELEC/releases/tag/v4.8), [ROCKNIX](https://github.com/ROCKNIX/distribution/releases/tag/20261202) (testing) | no |

### GameMT

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [GameMT E5](#gamemt-e5) | not confirmed | Linux | none found | none found | [GameMT E5 One Click Tool (rebuilds the SD card)](https://github.com/ethersloth/GameMT_E5_One_Click_Tool) (community) | no |
| [GameMT E5 Plus](#gamemt-e5-plus) | Rockchip RK3566 | Android, Linux | [241224 (v2, Chinese, Google apps)](https://drive.google.com/file/d/1Ck8I79lqLvlisPOtis6Zvp3gAQhHHlsw/view): full package, 908 MB, 2024-12-24, third party, link opens | [241224 (v2, Chinese, Google apps)](https://drive.google.com/file/d/1Ck8I79lqLvlisPOtis6Zvp3gAQhHHlsw/view), 908 MB, third party | [plumOS-RK3566](https://github.com/game-de-it/plumOS-RK3566/releases) (community), [GammaOS Core (beta 3)](https://github.com/TheGammaSqueeze/GammaOSCore/releases/tag/beta3) (testing), [dArkMoss](https://github.com/spruceUI/dArkMoss) (testing), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) (testing) | no |
| [GameMT E5 Ultra](#gamemt-e5-ultra) | Unisoc T620 | Android | none found | none found | none found | no |
| [GameMT E6](#gamemt-e6) | Rockchip RK3326 | Linux | 240316 (new display): full package, 395 MB, 2024-03-16, third party | none found | none found | no |
| [GameMT E6 Max](#gamemt-e6-max) | Allwinner A527 | Android | [V2.1P](https://github.com/TheGammaSqueeze/GammaOSNext/releases/download/v.1.0.0-GAMEMTE6MAX/a527_android13_pro2_card0_secure_E6_V2.1P.img) (inferred): full package, 1663 MB, 2025-08-15 (file date), third party, link opens | [V2.1P](https://github.com/TheGammaSqueeze/GammaOSNext/releases/download/v.1.0.0-GAMEMTE6MAX/a527_android13_pro2_card0_secure_E6_V2.1P.img), 1663 MB, third party | [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.1.0-GAMEMTE6MAX) | no |
| [GameMT E6 Plus](#gamemt-e6-plus) | Rockchip RK3566 | Android, Linux | [Android 13 (with Google apps)](https://archive.org/details/stock-linux-002) (inferred): full package, 927 MB, 2025-01-28 (file date), third party, link opens<br>[Stock_Linux-002](https://archive.org/download/stock-linux-002/Stock_Linux-002.rar): full package, 2340 MB, 2025-01-27 (file date), third party, link opens | [Android 13 (with Google apps)](https://archive.org/details/stock-linux-002), 927 MB, third party<br>[Stock_Linux-002](https://archive.org/download/stock-linux-002/Stock_Linux-002.rar), 2340 MB, third party | [GammaOS Core (beta 3)](https://github.com/TheGammaSqueeze/GammaOSCore/releases/tag/beta3) (testing) | no |

### GKD

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [GKD 350H](#gkd-350h) | Ingenic X1830 (from a third-party database, not confirmed) | Linux | none found | none found | none found | no |
| [GKD 350H Ultra](#gkd-350h-ultra) | Rockchip RK3576S | Android, Linux | none found | none found | [GammaOS Nano](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v1.4.1-GKD350HULTRA) | no |
| [GKD Bubble](#gkd-bubble) | Rockchip RK3566 | Android, Linux | [5.3](https://drive.google.com/drive/folders/1Dqr9037_jvCX2-VJsg-1xE2EhrN421Oz): full package, 2.5 GB, 2024-10-21, third party, link opens | [5.3](https://drive.google.com/drive/folders/1Dqr9037_jvCX2-VJsg-1xE2EhrN421Oz), 2.5 GB, third party | [muOS (MustardOS)](https://muos.dev/devices) (testing), [plumOS-RK3566](https://github.com/game-de-it/plumOS-RK3566/releases) (community), [plumOS-GKD](https://github.com/game-de-it/plumOS-GKD/releases) (community), [GammaOS Core (beta 3)](https://github.com/TheGammaSqueeze/GammaOSCore/releases/tag/beta3) (testing) | no |
| [GKD Mini](#gkd-mini) | not confirmed | Linux | none found | none found | none found | no |
| [GKD Mini Plus](#gkd-mini-plus) | Rockchip RK3566 | Linux | [5.3](https://drive.google.com/drive/folders/1Dqr9037_jvCX2-VJsg-1xE2EhrN421Oz): full package, 2.6 GB, 2024-10-24, third party, link opens | [5.3](https://drive.google.com/drive/folders/1Dqr9037_jvCX2-VJsg-1xE2EhrN421Oz), 2.6 GB, third party | [plumOS-RK3566](https://github.com/game-de-it/plumOS-RK3566/releases) (community), [plumOS-GKD](https://github.com/game-de-it/plumOS-GKD/releases) (community) | no |
| [GKD Pixel](#gkd-pixel) | Ingenic MIPS (exact chip not confirmed) | Linux | [2024-01-29](https://github.com/game-de-it/testrepo/releases/tag/GKDpixel_ENG_StockOS-2024-01-29): full package, 2.9 GB (3 parts), 2024-01-29, third party, link opens | [2024-01-29](https://github.com/game-de-it/testrepo/releases/tag/GKDpixel_ENG_StockOS-2024-01-29), 2.9 GB (3 parts), third party | [MinUI](https://github.com/shauninman/MinUI/releases), [GKDpixel StockOS v2 (modified original system)](https://github.com/game-de-it/GKDpixel_StockOS_v2/releases) (community) | no |
| [GKD Pixel 2](#gkd-pixel-2) | Rockchip RK3326S | Android, Linux | 2025.1.23: full package, about 44 GB (6 parts), 2025-02-14 (file date), third party | none found | [muOS (MustardOS)](https://muos.dev/devices), [ROCKNIX](https://github.com/ROCKNIX/distribution/releases/tag/20261202), [plumOS](https://github.com/game-de-it/plumOS-pixel2_v2/releases) (community), [twigUI (spruceOS)](https://github.com/spruceUI/twigUI/releases), [ROGUE OS](https://github.com/Ninoh-FOX/PIXEL2-ROGUE-OS/releases) (community), [TortOS](https://github.com/ericreinsmidt/TortOS/releases) (community), [ZyperOS](https://github.com/tarikbc/ZyperOS/releases) (testing), [GammaOS port (unofficial, Android 12)](https://github.com/JackyChenXY/gkd-pixel2-gammaos/releases) (community), [MinUI port](https://github.com/NukeBomB3000/minui-gkd-pixel2) (community), [Bloom](https://github.com/Bloom-CFW/Bloom-Previews) (testing), [Knulli](https://github.com/knulli-cfw/knulli-linux/releases/tag/20260511), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) (testing) | no |

### GPD

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [GPD XD](#gpd-xd) | Rockchip RK3288 (inferred) | Android | none found | none found | none found | no |
| [GPD XD Plus](#gpd-xd-plus) | MediaTek MT8176 (inferred) | Android | [1.14](https://drive.google.com/file/d/1Mksl-gFWAJN1KsWKeiI6834hFHAVkieS/view): full package, 2.6 GB, 2019-07-24, from the maker, link opens | [1.14](https://drive.google.com/file/d/1Mksl-gFWAJN1KsWKeiI6834hFHAVkieS/view), 2.6 GB | [LineageOS 18.1 by Black-Seraph (unofficial, beta 19)](https://archive.org/details/gpd-xdplus-vr-black-seraph-lineageos18.1-beta19) (community) | no |
| [GPD XP](#gpd-xp) | MediaTek Helio G95 (inferred) | Android | [1.41](https://drive.google.com/file/d/1T9xdAigKmxoEHiv2L3p07QXQWIc81SQf/view): full package, 2.7 GB, 2022-03-24, from the maker, link opens | [1.41](https://drive.google.com/file/d/1T9xdAigKmxoEHiv2L3p07QXQWIc81SQf/view), 2.7 GB | none found | no |
| [GPD XP Plus](#gpd-xp-plus) | MediaTek Dimensity 1200 (inferred) | Android | [1.07](https://drive.google.com/file/d/155fjm3zTaEgAAgiUxuNxw7AXleTmpSRB/view): full package, 4.3 GB, 2022-08-21, from the maker, link opens | [1.07](https://drive.google.com/file/d/155fjm3zTaEgAAgiUxuNxw7AXleTmpSRB/view), 4.3 GB | none found | no |

### Hardkernel

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [Odroid Go (ESP32)](#odroid-go) | Espressif ESP32 | Other | [Go-Play 20181004](https://github.com/OtherCrashOverride/go-play/releases/download/20181004/Go-Play.fw): type not stated, 3.5 MB, 2018-10-04, third party, link opens | none found | [Retro-Go](https://github.com/ducalex/retro-go), [Retro-ESP32](https://github.com/retro-esp32/RetroESP32) (community) | no |
| [Odroid Go Advance / Black Edition](#odroid-go-advance) | Rockchip RK3326 | Linux | Ubuntu 20.04 with EmulationStation: full package, 2020-05-03 (announced), from the maker | none found | [ROCKNIX](https://rocknix.org/devices/hardkernel/odroid-go-advance/), [Batocera](https://batocera.org/download), [EmuELEC 4.8](https://github.com/EmuELEC/EmuELEC/releases/tag/v4.8), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624) (inferred), [ArkOS](https://github.com/christianhaitian/arkos), [JELOS](https://github.com/JustEnoughLinuxOS/distribution), [dArkOS](https://github.com/christianhaitian/dArkOS/releases/tag/v11172026) | no |
| [Odroid Go Super](#odroid-go-super) | Rockchip RK3326 | Linux | 2.0 (Ubuntu 20.04 with EmulationStation): full package, 2020-12-22 (announced), from the maker | none found | [ROCKNIX](https://rocknix.org/devices/hardkernel/odroid-go-super/), [Batocera](https://batocera.org/download), [RetroOZ](https://github.com/southoz/RetroOZ) (community), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624) (inferred), [EmuELEC](https://github.com/EmuELEC/EmuELEC/releases/tag/v4.8), [JELOS](https://github.com/JustEnoughLinuxOS/distribution) | no |
| [Odroid Go Ultra](#odroid-go-ultra) | Amlogic S922X | Linux | Ubuntu with EmulationStation: full package, from the maker | none found | [ROCKNIX](https://rocknix.org/devices/hardkernel/odroid-go-ultra/), [Batocera](https://batocera.org/download), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624), [JELOS](https://github.com/JustEnoughLinuxOS/distribution) | no |

### KONKR (AYANEO)

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [KONKR Pocket ADVANCE](#konkr-pocket-advance) | MediaTek Helio G90T | Android | [20260918](https://drive.google.com/file/d/1S3IVwc0tLYlrfT1Zn-LGnFnzW2oyCMVQ): full package, 1.3 GB, 2026-09-18 (file date), from the maker, link opens | [20260918](https://drive.google.com/file/d/1S3IVwc0tLYlrfT1Zn-LGnFnzW2oyCMVQ), 1.3 GB | [GammaOS Pico](https://github.com/TheGammaSqueeze/GammaOSPico/releases/tag/v1.2.0), [pico-advance](https://github.com/ChunkLeChuck/pico-advance/releases) (community) | no |
| [KONKR Pocket BLOCK](#konkr-pocket-block) | MediaTek Helio G85 | Android | [20261022](https://drive.google.com/file/d/1OPQQmcfm2jRFMJpBETGUk3SGVKO9rUuZ): full package, 1.1 GB, 2026-10-22 (file date), from the maker, link opens | [20261022](https://drive.google.com/file/d/1OPQQmcfm2jRFMJpBETGUk3SGVKO9rUuZ), 1.1 GB | [GammaOS Pico](https://github.com/TheGammaSqueeze/GammaOSPico/releases/tag/v1.2.0) | no |
| [KONKR Pocket FIT](#konkr-pocket-fit) | Qualcomm Snapdragon G3 Gen 3 (SM8650 family) | Android, Linux | [20251226.0651](https://drive.google.com/drive/folders/1aW26yzBet-497ec_sm9xqXt8WHsiDjNy): full package, 4.1 GB, 2025-12-26 (file date), from the maker, link opens | [20251226.0651](https://drive.google.com/drive/folders/1aW26yzBet-497ec_sm9xqXt8WHsiDjNy), 4.1 GB | [ROCKNIX](https://github.com/ROCKNIX/distribution/releases/tag/20261202), [Batocera](https://batocera.org/download), [Armada OS](https://armadaos.dev/devices/supported-devices/), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya) | no |
| [KONKR Pocket FIT Elite](#konkr-pocket-fit-elite) | Qualcomm Snapdragon 8 Elite (SM8750 family) | Android, Linux | [20260409.1746](https://drive.google.com/drive/folders/16bLAnrOMM--wA7MGTYx3NtEwpfdAEiL3): full package, 3.9 GB, 2026-04-09 (file date), from the maker, link opens | [20260409.1746](https://drive.google.com/drive/folders/16bLAnrOMM--wA7MGTYx3NtEwpfdAEiL3), 3.9 GB | [ROCKNIX](https://github.com/ROCKNIX/distribution/releases/tag/20261202), [Batocera](https://batocera.org/download), [Armada OS](https://armadaos.dev/devices/supported-devices/), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya) | no |

### KTPocket

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [KTPocket KT-R1](#ktpocket-kt-r1) | MediaTek Helio G99 | Android | [230726](https://drive.google.com/file/d/1SD--Ns0wbqkyk8FqrhD4hCi8Jgj3Sspy/view): full package, 1.8 GB, 2023-07-26, third party, link opens | [230726](https://drive.google.com/file/d/1SD--Ns0wbqkyk8FqrhD4hCi8Jgj3Sspy/view), 1.8 GB, third party | [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.0.0-KTR1), [GammaOS-MTK](https://github.com/TheGammaSqueeze/GammaOS-MTK) | no |
| [KTPocket KT-R2](#ktpocket-kt-r2) | MediaTek Dimensity 7300 | Android | none found | none found | none found | no |

### Logitech

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [Logitech G Cloud](#logitech-g-cloud) | Qualcomm Snapdragon 720G (inferred) | Android | SQ02K.00.230/003 (worldwide), SQ02K.50.230/003 (Europe): only over the air or announced, no file found, 2026-06-08, from the maker | none found | none found | no |

### MagicX

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [MagicX Mini Dream](#magicx-mini-dream) | MediaTek Dimensity 7300 (one of four announced versions) | Android | none found | none found | none found | no |
| [MagicX Mini Zero 28](#magicx-mini-zero-28) | Allwinner A133P | Android, Linux | [2.1](https://github.com/Magicx-Breeze/Dawn/releases/tag/Mini28_V2.1): full package, 1309 MB, 2025-03-13, from the maker, link opens | [2.1](https://github.com/Magicx-Breeze/Dawn/releases/tag/Mini28_V2.1), 1309 MB | [GammaOS Nano](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v1.4.1-MAGICXMINIZERO28), [MinUI](https://github.com/shauninman/MinUI/releases), [MinUI with Moss](https://github.com/shauninman/Moss-zero28/releases), [muOS (MustardOS)](https://muos.dev/devices) (testing), [GammaOS Core (beta 3)](https://github.com/TheGammaSqueeze/GammaOSCore/releases/tag/beta3) (testing), [Bloom](https://github.com/Bloom-CFW/Bloom-Previews) (testing), [Knulli](https://github.com/knulli-cfw/knulli-linux/releases/tag/20260511) (testing), [oakMOSS](https://github.com/spruceUI/oakMOSS) (testing), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) | no |
| [MagicX One 35](#magicx-one-35) | not confirmed | Android | [20260110 (0.1 beta)](https://github.com/Magicx-Breeze/One35/releases/tag/Firmware-update-0.1): update from 20251218, 3 MB, 2026-01-10, from the maker, link opens | none found | none found | no |
| [MagicX XU10](#magicx-xu10) | Rockchip RK3326 | Linux | none found | none found | [ROCKNIX](https://rocknix.org/devices/powkiddy/xu10/), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624), [AmberELEC](https://github.com/AmberELEC/AmberELEC) (testing), [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [JELOS](https://github.com/JustEnoughLinuxOS/distribution), [dArkMoss](https://github.com/spruceUI/dArkMoss) (testing), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) (testing) | no |
| [MagicX XU20 V32](#magicx-xu20-v32) | Allwinner A133P | Android, Linux | [1](https://github.com/Magicx-Breeze/XU20_V32/releases/tag/XU20_v1): full package, 1393 MB, 2025-09-12, from the maker, link opens | [1](https://github.com/Magicx-Breeze/XU20_V32/releases/tag/XU20_v1), 1393 MB | [GammaOS Nano](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v1.4.1-MAGICXXURETROX20V32), [plumOS](https://github.com/game-de-it/plumOS-XU20V32/releases) (community), [Knulli](https://github.com/knulli-cfw/knulli-linux/releases/tag/20260511) (testing), [MustardOS (muOS)](https://muos.dev/installation) (testing), [oakMOSS](https://github.com/spruceUI/oakMOSS) (testing), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) | no |
| [MagicX XU Mini M](#magicx-xu-mini-m) | Rockchip RK3326 or RK3562 (sources disagree) | Linux | [2 (20240811)](https://github.com/game-de-it/XU_MINI_M/releases/tag/XU_MINI_M_StockOS_20240811): full package, 4319 MB (3 parts), 2024-08-11, third party, link opens | [2 (20240811)](https://github.com/game-de-it/XU_MINI_M/releases/tag/XU_MINI_M_StockOS_20240811), 4319 MB (3 parts), third party | [ROCKNIX](https://rocknix.org/devices/magicx/xu-mini-m/), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624), [muOS (MustardOS)](https://muos.dev/devices) (testing), [MinUI](https://github.com/shauninman/MinUI/releases), [MinUI with Moss](https://github.com/shauninman/Moss-magicmini/releases), [plumOS (ended)](https://github.com/game-de-it/XU_MINI_M/releases/tag/plumOS_XU_MINI_M_1.0) (community), [mochi-os](https://github.com/blitz774/mochi-os) (testing), [Knulli](https://github.com/knulli-cfw/knulli-linux/releases/tag/20260511), [dArkMoss](https://github.com/spruceUI/dArkMoss) (testing), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) | no |
| [MagicX Zero 40](#magicx-zero-40) | Allwinner A133P | Android | [1](https://github.com/Magicx-Breeze/Zero40/releases/tag/Zero40_V1): full package, 1467 MB, 2025-06-26, from the maker, link opens | [1](https://github.com/Magicx-Breeze/Zero40/releases/tag/Zero40_V1), 1467 MB | [GammaOS Nano](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v1.4.1-MAGICXZERO40), [DEDICATED OS](https://github.com/dedicated-os), [Knulli](https://github.com/knulli-cfw/knulli-linux/releases/tag/20260511) (testing), [MustardOS (muOS)](https://muos.dev/installation) (testing), [oakMOSS](https://github.com/spruceUI/oakMOSS) (testing), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) | no |

### MANGMI

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [MANGMI Air X](#mangmi-air-x) | Qualcomm Snapdragon 662 (SM6115) | Android, Linux | [1.1.14 (MQ65)](https://drive.google.com/file/d/1ljzXvfpOKgTC-O_QI4ZUDdAyFmkQmceW/view): full package, 2.8 GB, 2026-06-18, from the maker, link opens | [1.1.14 (MQ65)](https://drive.google.com/file/d/1ljzXvfpOKgTC-O_QI4ZUDdAyFmkQmceW/view), 2.8 GB | [ROCKNIX](https://rocknix.org/devices/mangmi/air-x/), [Batocera](https://batocera.org/download), [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.2.0-MANGMIAIRX), [REG-Linux](https://reglinux.org/download/) (testing) | no |
| [MANGMI Air X Pro](#mangmi-air-x-pro) | Qualcomm Snapdragon 865 (SM8250) | Android | none found | none found | none found | no |
| [MANGMI Air Y](#mangmi-air-y) | Qualcomm Snapdragon 662 (SM6115) | Android, Linux | [1.1.24](https://drive.google.com/file/d/1XilBF-Qt1KjtPZ9qaDkcvaHc6-SH6WAx/view): full package, 2.9 GB, 2026-08-12, from the maker, link opens | [1.1.24](https://drive.google.com/file/d/1XilBF-Qt1KjtPZ9qaDkcvaHc6-SH6WAx/view), 2.9 GB | [ROCKNIX](https://github.com/ROCKNIX/distribution/releases/tag/20261202), [Batocera](https://batocera.org/download) | no |
| [MANGMI Air Y Pro](#mangmi-air-y-pro) | Qualcomm Snapdragon 865 (SM8250) | Android, Linux | [1.0.62](https://drive.google.com/file/d/18hLXf0oNT49b091v5s8KEI8RABNMwivd/view): full package, 2.9 GB, 2026-08-08, from the maker, link opens | [1.0.62](https://drive.google.com/file/d/18hLXf0oNT49b091v5s8KEI8RABNMwivd/view), 2.9 GB | [ROCKNIX](https://github.com/ROCKNIX/distribution/releases/tag/20261202), [Batocera](https://batocera.org/download), [Armada](https://armadaos.dev/devices/supported-devices/), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya) | no |
| [MANGMI Pocket Max](#mangmi-pocket-max) | Qualcomm Snapdragon 865 (SM8250) | Android, Linux | 1.0.73: only over the air or announced, no file found, 2.47 GB, 2026-12-22 (announced), third party | [1.0.39](https://drive.google.com/file/d/1cmt5z5zw-YYzrQ5SMXXA7ehNGgHYRdzU/view), 2.8 GB | [ROCKNIX](https://github.com/ROCKNIX/distribution/releases/tag/20261202), [Batocera](https://batocera.org/download), [Armada](https://armadaos.dev/devices/supported-devices/), [REG-Linux](https://reglinux.org/download/) (testing), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya) | no |

### Miyoo

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [Miyoo A30](#miyoo-a30) | Allwinner A33 (inferred) | Linux | [20240713](https://drive.google.com/file/d/13xynSPzmfukWPcI-GCpm0Zepd9-NH1Bn/view): update only, 28 MB, 2024-07-13 (file date), from the maker, link opens | none found | [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0), [MinUI](https://github.com/shauninman/MinUI/releases), [MyMinUI](https://github.com/Turro75/MyMinUI) (community), [plumOS-A30](https://github.com/game-de-it/plumOS-A30) (community), [CarlOS](https://github.com/CarlosPix/CarlOS) (community), [BTN](https://github.com/Rparadise-Team/BTN) (testing), [REG-Linux](https://reglinux.org/download/) | no |
| [Miyoo Flip / Flip V2](#miyoo-flip) | Rockchip RK3566 | Android, Linux | [202509](https://drive.google.com/file/d/132HbmE9MvwDZDCYb3dWBZkrzAdN0o4U1/view): update only, 58 MB, 2025-09-01 (file date), from the maker, link not checked | none found | [Knulli](https://knulli.org/devices/miyoo/flip/), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0), [MinUI](https://github.com/shauninman/MinUI/releases), [GammaOS Core Beta 3 (Android 13)](https://github.com/TheGammaSqueeze/GammaOSCore/releases/tag/beta3) (testing), [Zlyme](https://github.com/Zetarancio/zlyme) (community), [CarlOS](https://github.com/CarlosPix/CarlOS) (community), [Surwish OS](https://github.com/Surwish/Surwish-Miyoo-Flip) (community), [plumOS-MF](https://github.com/game-de-it/plumOS-MF) (community) | no |
| [Miyoo Mini Flip](#miyoo-mini-flip) | SigmaStar SSD202D | Linux | [261130](https://drive.google.com/file/d/1hGzH4eV8K6vbDMCm2O4XTf2ZICrSBJvE/view): update only, 15 MB, 2026-11-30 (file date), from the maker, link not checked | none found | [Onion (4.4 beta)](https://github.com/OnionUI/Onion) (testing), [Allium](https://github.com/goweiwen/Allium), [sprigUI](https://github.com/spruceUI/sprigUI), [Koriki](https://github.com/Rparadise-Team/Koriki), [MinUI](https://github.com/shauninman/MinUI/releases), [MyMinUI](https://github.com/Turro75/MyMinUI) (community), [RedOnion](https://github.com/Amiga500/Onion) (community), [plumOS-MMF](https://github.com/game-de-it/plumOS-MMF) (community), [BananaOS](https://github.com/Bananalinux/BananaOS-MiniFlip) (testing), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) | no |
| [Miyoo Mini Plus](#miyoo-mini-plus) | SigmaStar SSD202D | Linux | [0628 (202306282128)](https://drive.google.com/file/d/1GNSwiPOWEl2cLq2ZlK0jqDYIf5HMF0Mj/view): update only, 29 MB, 2023-06-28 (file date), from the maker, link not checked | none found | [Onion](https://github.com/OnionUI/Onion), [Allium](https://github.com/goweiwen/Allium), [sprigUI](https://github.com/spruceUI/sprigUI), [Koriki](https://github.com/Rparadise-Team/Koriki), [MinUI](https://github.com/shauninman/MinUI/releases), [MyMinUI](https://github.com/Turro75/MyMinUI) (community), [RedOnion](https://github.com/Amiga500/Onion) (community), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) | no |
| [Miyoo Mini Plus V2](#miyoo-mini-plus-v2) | Rockchip RK3562 | Linux | none found | none found | none found | no |
| [Miyoo Mini V1, V2, V3](#miyoo-mini) | SigmaStar SSD202D | Linux | 202306111426: type not stated, 2023-06-11 (file date), third party | none found | [Onion](https://github.com/OnionUI/Onion), [Allium](https://github.com/goweiwen/Allium), [sprigUI](https://github.com/spruceUI/sprigUI), [Koriki](https://github.com/Rparadise-Team/Koriki), [MinUI](https://github.com/shauninman/MinUI/releases), [MyMinUI](https://github.com/Turro75/MyMinUI) (community), [RedOnion](https://github.com/Amiga500/Onion) (community), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) | no |
| [Miyoo Mini V4](#miyoo-mini-v4) | SigmaStar SSD202D | Linux | [1027 (202310271401)](https://drive.google.com/file/d/1ibbkcYfxOPA9D1MqRLRMUiqVFXIRxvI0/view): type not stated, 158 MB, 2023-10-27 (file date), from the maker, link not checked | none found | [Onion](https://github.com/OnionUI/Onion), [Allium](https://github.com/goweiwen/Allium), [sprigUI](https://github.com/spruceUI/sprigUI), [Koriki](https://github.com/Rparadise-Team/Koriki), [MinUI](https://github.com/shauninman/MinUI/releases), [MyMinUI](https://github.com/Turro75/MyMinUI) (community), [RedOnion](https://github.com/Amiga500/Onion) (community) | no |
| [New BittBoy (V1 to V3.5)](#miyoo-bittboy) | Allwinner F1C100s / F1C500s | Linux | [MIYOO_V20_6](https://drive.google.com/file/d/1nsqBDYkV2WJldPlWwMVr_ZDYGWhXooqf/view): type not stated, 8.4 MB, 2020-03-10 (file date), third party, link opens | [stock V2](https://drive.google.com/file/d/1d_HOcSpaksg8QfYX4H0Hp9BRu_F_c1eb/view), 4.3 MB, third party | [MiyooCFW](https://github.com/TriForceX/MiyooCFW) | no |

### Nintendo

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [Nintendo Switch (v1, v2, Lite, OLED)](#nintendo-switch) | NVIDIA Tegra X1 | Android, Linux | none found | none found | [LineageOS (official)](https://wiki.lineageos.org/devices/nx/), [LineageOS (official), tablet version](https://wiki.lineageos.org/devices/nx_tab/), [L4T Ubuntu Noble (Switchroot)](https://wiki.switchroot.org/wiki/linux/l4t-ubuntu-noble-installation-guide), [L4T Lakka (Switchroot)](https://wiki.switchroot.org/wiki/linux/l4t-lakka-install-update-guide) | official (`nx`) |

### Powkiddy

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [Powkiddy A9](#powkiddy-a9) | not confirmed | Linux | version not stated: type not stated, 777 MB, 2023-10-01 (file date), third party | none found | none found | no |
| [Powkiddy A13 / A12](#powkiddy-a13) | Rockchip RK3128 | Linux | version not stated: type not stated, 4302 MB, 2023-10-01 (file date), third party | none found | [Batocera (version 35, no longer updated)](https://batocera.org/download), [rk3128-cfw (ended)](https://github.com/Ruka-CFW/rk3128-cfw) (community), [Knulli](https://github.com/knulli-cfw/knulli-linux/releases/tag/20260511) | no |
| [Powkiddy Q90 / V90 / Q20](#powkiddy-q90) | Allwinner F1C100s family (not confirmed) | Linux | version not stated: full package, 607 MB, 2024-05-03 (file date), third party | none found | [MiyooCFW](https://github.com/TriForceX/MiyooCFW/releases) (community) | no |
| [Powkiddy RGB10](#powkiddy-rgb10) | Rockchip RK3326 | Linux | none found | none found | [ROCKNIX](https://rocknix.org/devices/powkiddy/rgb10/), [Batocera](https://batocera.org/download), [dArkOS](https://github.com/christianhaitian/dArkOS/releases), [ArkOS (archived, replaced by dArkOS)](https://github.com/christianhaitian/arkos/wiki), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624), [JELOS](https://github.com/JustEnoughLinuxOS/distribution) | no |
| [Powkiddy RGB10 Max](#powkiddy-rgb10-max) | Rockchip RK3326 | Linux | none found | none found | [RetroOZ](https://github.com/southoz/RetroOZ) (community) | no |
| [Powkiddy RGB10 Max 3](#powkiddy-rgb10-max-3) | Rockchip RK3566 | Android, Linux | none found | none found | [ROCKNIX](https://rocknix.org/devices/powkiddy/rgb10-max-3/), [Batocera](https://batocera.org/download), [plumOS-RK3566](https://github.com/game-de-it/plumOS-RK3566/releases) (community), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624), [GammaOS Core (beta 3)](https://github.com/TheGammaSqueeze/GammaOSCore/releases/tag/beta3) (testing), [JELOS](https://github.com/JustEnoughLinuxOS/distribution) | no |
| [Powkiddy RGB10 Max 3 Pro](#powkiddy-rgb10-max-3-pro) | Amlogic A311D | Linux | none found | none found | [ROCKNIX](https://rocknix.org/devices/powkiddy/rgb10-max-3-pro/), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624), [JELOS](https://github.com/JustEnoughLinuxOS/distribution) | no |
| [Powkiddy RGB10X](#powkiddy-rgb10x) | Rockchip RK3326 | Linux | none found | none found | [ROCKNIX](https://rocknix.org/devices/powkiddy/rgb10x/), [ArkOS (archived, replaced by dArkOS)](https://github.com/christianhaitian/arkos/wiki) | no |
| [Powkiddy RGB20 Pro](#powkiddy-rgb20-pro) | Rockchip RK3566 | Android, Linux | none found | none found | [ROCKNIX](https://rocknix.org/devices/powkiddy/rgb20-pro/), [Batocera](https://batocera.org/download), [dArkOS](https://github.com/christianhaitian/dArkOS/releases), [plumOS-RK3566](https://github.com/game-de-it/plumOS-RK3566/releases) (community), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624), [GammaOS Core (beta 3)](https://github.com/TheGammaSqueeze/GammaOSCore/releases/tag/beta3) (testing), [MustardOS (muOS)](https://muos.dev/installation) (testing) | no |
| [Powkiddy RGB20S](#powkiddy-rgb20s) | Rockchip RK3326 | Linux | version not stated: full package, 13255 MB, 2025-06-23 (file date), third party | none found | [ROCKNIX](https://github.com/ROCKNIX/distribution/releases/tag/20261202), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624), [ArkOS-R3XS (archived)](https://github.com/AeolusUX/ArkOS-R3XS) (community), [AmberELEC](https://github.com/AmberELEC/AmberELEC) (testing), [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [ZyperOS](https://github.com/tarikbc/ZyperOS) | no |
| [Powkiddy RGB20SX](#powkiddy-rgb20sx) | Rockchip RK3566 | Android, Linux | none found | none found | [ROCKNIX](https://rocknix.org/devices/powkiddy/rgb20sx/), [Batocera](https://batocera.org/download), [plumOS-RK3566](https://github.com/game-de-it/plumOS-RK3566/releases) (community), [GammaOS Core (beta 3)](https://github.com/TheGammaSqueeze/GammaOSCore/releases/tag/beta3) (testing), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) | no |
| [Powkiddy RGB30](#powkiddy-rgb30) | Rockchip RK3566 | Android, Linux | none found | none found | [ROCKNIX](https://rocknix.org/devices/powkiddy/rgb30/), [Knulli](https://knulli.org/devices/), [Batocera](https://batocera.org/download), [dArkOS](https://github.com/christianhaitian/dArkOS/releases), [plumOS-RK3566](https://github.com/game-de-it/plumOS-RK3566/releases) (community), [MinUI](https://github.com/shauninman/MinUI/releases), [MinUI with Moss](https://github.com/shauninman/Moss/releases), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624), [GammaOS Core (beta 3)](https://github.com/TheGammaSqueeze/GammaOSCore/releases/tag/beta3) (testing), [JELOS](https://github.com/JustEnoughLinuxOS/distribution), [MustardOS (muOS)](https://muos.dev/installation) (testing), [dArkMoss](https://github.com/spruceUI/dArkMoss) (testing), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) | no |
| [Powkiddy RK2023](#powkiddy-rk2023) | Rockchip RK3566 | Linux | [ArkOS image](https://1drv.ms/u/s!AuTit4vDCXFOsVCAaNa91bzP_l7G?e=mfXtQX): full package, from the maker, link refused our check | none found | [ROCKNIX](https://rocknix.org/devices/powkiddy/rk2023/), [Batocera](https://batocera.org/download), [dArkOS](https://github.com/christianhaitian/dArkOS/releases), [ArkOS (archived, replaced by dArkOS)](https://github.com/christianhaitian/arkos/wiki), [plumOS-RK3566](https://github.com/game-de-it/plumOS-RK3566/releases) (community), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624), [JELOS](https://github.com/JustEnoughLinuxOS/distribution) | no |
| [Powkiddy V20](#powkiddy-v20) | Allwinner A133 | Linux | none found | none found | [Knulli](https://knulli.org/devices/), [MustardOS (muOS)](https://muos.dev/installation) (testing), [oakMOSS](https://github.com/spruceUI/oakMOSS) (testing), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) (testing) | no |
| [Powkiddy V90S](#powkiddy-v90s) | Allwinner A133P | Linux | [version not stated](https://github.com/game-de-it/testrepo/releases/tag/V90S_stockOS): full package, 4430 MB (3 parts), 2025-05-30 (file date), third party, link opens | [version not stated](https://github.com/game-de-it/testrepo/releases/tag/V90S_stockOS), 4430 MB (3 parts), third party | [Knulli](https://github.com/knulli-cfw/distribution/releases/tag/20250813), [plumOS](https://github.com/game-de-it/plumOS-V90S_V2/releases) (community), [MustardOS (muOS)](https://muos.dev/installation) (testing), [oakMOSS](https://github.com/spruceUI/oakMOSS) (testing), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0) (testing) | no |
| [Powkiddy X2](#powkiddy-x2) | not confirmed | Linux | version not stated: type not stated, 1114 MB, 2023-10-01 (file date), third party | none found | none found | no |
| [Powkiddy X15](#powkiddy-x15) | not confirmed | Android | version not stated: full package, 3189 MB, 2023-08-31 (file date), third party | none found | none found | no |
| [Powkiddy X18](#powkiddy-x18) | not confirmed | Android | version not stated: full package, 3215 MB, 2023-08-31 (file date), third party | none found | none found | no |
| [Powkiddy X18S](#powkiddy-x18s) | Unisoc T618 (inferred) | Android | [vVI130007 (GMS)](https://drive.google.com/file/d/1QwAvF9744hQXxFCmZCzktCGb-9i1UfPA/view): full package, 1.6 GB, 2022-01-18 (file date), from the maker, link opens | [vVI130007 (GMS)](https://drive.google.com/file/d/1QwAvF9744hQXxFCmZCzktCGb-9i1UfPA/view), 1.6 GB | none found | no |
| [Powkiddy X28](#powkiddy-x28) | Unisoc T618 (inferred) | Android | [June 11](https://1drv.ms/f/s!AuTit4vDCXFOtEnO4hay-DXEpfGh?e=ItpRwN): type not stated, from the maker, link refused our check | none found | none found | no |
| [Powkiddy X35H](#powkiddy-x35h) | Rockchip RK3566 | Android, Linux | none found | none found | [ROCKNIX](https://rocknix.org/devices/powkiddy/x35h/), [GammaOS Core (beta 3)](https://github.com/TheGammaSqueeze/GammaOSCore/releases/tag/beta3) (testing), [darkos_x35](https://github.com/AveyondFly/darkos_x35) (community) | no |
| [Powkiddy X35S](#powkiddy-x35s) | Rockchip RK3566 | Android, Linux | none found | none found | [ROCKNIX](https://rocknix.org/devices/powkiddy/x35s/), [Batocera](https://batocera.org/download), [GammaOS Core (beta 3)](https://github.com/TheGammaSqueeze/GammaOSCore/releases/tag/beta3) (testing), [darkos_x35](https://github.com/AveyondFly/darkos_x35) (community) | no |
| [Powkiddy X51](#powkiddy-x51) | Actions ATM7051 family (not confirmed) | Linux | version not stated: type not stated, 60 MB, 2023-10-24 (file date), third party | none found | [Powkiddy X39 Pro/X45/X51/X70 CFW](https://github.com/scooper540/powkiddy-X39-X45-X51-X70-cfw/releases) (community) | no |
| [Powkiddy X55](#powkiddy-x55) | Rockchip RK3566 | Android, Linux | [JELOS 20240313](https://archive.org/download/jelos-x55/JELOS-RK3566-X55.aarch64-20240313.img.gz): full package, 1099 MB, 2024-03-13, third party, link opens | [JELOS 20240313](https://archive.org/download/jelos-x55/JELOS-RK3566-X55.aarch64-20240313.img.gz), 1099 MB, third party | [ROCKNIX](https://rocknix.org/devices/powkiddy/x55/), [Knulli](https://knulli.org/devices/), [Batocera](https://batocera.org/download), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624), [GammaOS Core (beta 3)](https://github.com/TheGammaSqueeze/GammaOSCore/releases/tag/beta3) (testing), [JELOS](https://github.com/JustEnoughLinuxOS/distribution) | no |
| [Powkiddy X70](#powkiddy-x70) | Actions ATM7051 | Linux | 2.0 (230822): full package, 83 MB, 2023-08-22, third party | none found | [Powkiddy X39 Pro/X45/X51/X70 CFW](https://github.com/scooper540/powkiddy-X39-X45-X51-X70-cfw/releases) (community) | no |

### Razer

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [Razer Edge](#razer-edge) | Qualcomm Snapdragon G3x Gen 1 (inferred) | Android | RazerEdge5G-12-user-155: only over the air or announced, no file found, 2025-01-08, third party | none found | [LineageOS](https://wiki.lineageos.org/devices/nicole/) | official (`nicole`) |

### Retroid

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [Retroid Pocket 2](#retroid-pocket-2) | MediaTek MT6580A | Android | [Android 8.1 (no version given)](https://wiki.retroidhandhelds.com/index.php?title=Firmware): type not stated, from the maker, link **dead** | none found | [LineageOS 15.1 / 16.0 (unofficial)](https://github.com/turtleletortue/android_device_retroid_pocket2/releases) (community) | no |
| [Retroid Pocket 2+](#retroid-pocket-2-plus) | Unisoc Tiger T310 | Android, Linux | [no version given](https://droix.net/knowledge-base/kb-dl/retroid-pocket-2-plus-stock-firmware/Unversioned/): full package, 2023-07-10 (file date), third party, link not checked | none found | [LineageOS 19.1 (unofficial)](https://github.com/turtleletortue/android_device_retroid_pocket2plus/releases) (community), [GarlicOS microSD boot loader](https://github.com/GarlicOS/bootloader_retroid_pocket2plus/releases/tag/v1.0.0) (community), [GarlicOS 2](https://www.patreon.com/posts/garlicos-2-0-2-103615456) (testing) | no |
| [Retroid Pocket 2S](#retroid-pocket-2s) | Unisoc Tiger T610 | Android | none found | none found | [GarlicOS 2](https://www.patreon.com/posts/garlicos-2-0-2-103615456) (testing) | no |
| [Retroid Pocket 3](#retroid-pocket-3) | Unisoc Tiger T310 | Android | none found | none found | none found | no |
| [Retroid Pocket 3+](#retroid-pocket-3-plus) | Unisoc Tiger T618 | Android | 1.0.0.86: only over the air or announced, no file found, 2024-07-25 (announced), from the maker | none found | none found | no |
| [Retroid Pocket 4](#retroid-pocket-4) | MediaTek Dimensity 900 | Android | none found | none found | none found | no |
| [Retroid Pocket 4 Pro](#retroid-pocket-4-pro) | MediaTek Dimensity 1100 | Android | 1.0.0.167: only over the air or announced, no file found, from the maker | [2024-06-28](https://drive.google.com/file/d/1ZuMW-1Jkb9MIDcJBuXovUzQYbIBN0ZA-), 5.2 GB, third party | [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.0.0-RETROIDPOCKET4PRO) | no |
| [Retroid Pocket 5](#retroid-pocket-5) | Qualcomm Snapdragon 865 (SM8250) | Android, Linux | none found | none found | [ROCKNIX](https://rocknix.org/devices/retroid/retroid-pocket-5/), [Batocera](https://batocera.org/download), [Knulli](https://knulli.org/devices/goretroid/retroid-pocket-5/), [Armada OS](https://armadaos.dev/devices/supported-devices/), [Armbian (community board file)](https://github.com/armbian/build/blob/main/config/boards/retroidpocket-rp5.csc) (community), [AshFall (LineageOS 24.0, unofficial)](https://github.com/ashfall-rom/ashfall/releases/tag/v1.5.5) (community), [REG-Linux](https://reglinux.org/download/), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya), [pocknix-os](https://github.com/shuuri-labs/pocknix-os) | no |
| [Retroid Pocket 6](#retroid-pocket-6) | Qualcomm Snapdragon 8 Gen 2 (QCS8550) | Android, Linux | 1.0.0.404: only over the air or announced, no file found, from the maker | none found | [LineageOS (official)](https://wiki.lineageos.org/devices/RP6/), [ROCKNIX](https://rocknix.org/devices/retroid/retroid-pocket-6/), [Batocera](https://batocera.org/download), [Armada OS](https://armadaos.dev/devices/supported-devices/), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya), [pocknix-os](https://github.com/shuuri-labs/pocknix-os) | official (`RP6`) |
| [Retroid Pocket Classic](#retroid-pocket-classic) | Qualcomm Snapdragon G1 Gen 2 (SM4450) | Android, Linux | [1.0.0.44](https://github.com/TheGammaSqueeze/Retroid_Pocket_Stock_Firmware/releases/tag/Android14_RPClassic_V1.0.0.44_20250416_161317_user.7z): full package, 2.3 GB (2 parts), 2025-04-16 (file date), third party, link opens | [1.0.0.44](https://github.com/TheGammaSqueeze/Retroid_Pocket_Stock_Firmware/releases/tag/Android14_RPClassic_V1.0.0.44_20250416_161317_user.7z), 2.3 GB (2 parts), third party | [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.0.0-RETROIDPOCKETCLASSIC), [ROCKNIX](https://github.com/ROCKNIX/distribution/releases/tag/20261202), [Batocera](https://batocera.org/download) | no |
| [Retroid Pocket Classic 6 (six-button version)](#retroid-pocket-classic-6) | Qualcomm Snapdragon G1 Gen 2 (SM4450) | Android, Linux | none found | none found | [ROCKNIX](https://github.com/ROCKNIX/distribution/releases/tag/20261202) | no |
| [Retroid Pocket Duo](#retroid-pocket-duo) | Qualcomm Dragonwing Q-7790 (CQ7790S) | Android, Linux | none found | none found | [LineageOS (official)](https://wiki.lineageos.org/devices/RPDuo/), [Armada OS](https://armadaos.dev/devices/supported-devices/), [Batocera](https://github.com/batocera-linux/batocera.linux/tree/master/board/batocera/qualcomm/sm7750) (testing), [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases) (testing) | official (`RPDuo`) |
| [Retroid Pocket Duo Lite](#retroid-pocket-duo-lite) | Qualcomm Dragonwing QCS6125 (SM6125) | Android, Linux | none found | none found | [ROCKNIX](https://github.com/ROCKNIX/distribution/releases/tag/20261202), [Batocera](https://github.com/batocera-linux/batocera.linux/tree/master/board/batocera/qualcomm/sm6115) (testing), [BananaOS port for Pocket Duo Lite](https://github.com/rzrbld/bananaos_duo) (testing), [GammaOS Nano](https://github.com/TheGammaSqueeze/GammaOSNext/releases) (testing) | no |
| [Retroid Pocket Duo Lite Plus](#retroid-pocket-duo-lite-plus) | Qualcomm Dragonwing Q-7790 | Android, Linux | none found | none found | [Armada OS](https://armadaos.dev/devices/supported-devices/), [Batocera](https://github.com/batocera-linux/batocera.linux/tree/master/board/batocera/qualcomm/sm7750) (testing), [GammaOS Nano](https://github.com/TheGammaSqueeze/GammaOSNext/releases) (testing) | no |
| [Retroid Pocket Flip](#retroid-pocket-flip) | Unisoc Tiger T618 | Android | [1.0.1.9](https://droix.net/knowledge-base/kb-dl/retroid-pocket-flip-stock-firmware/v1.0.1.9/): full package, 2 GB, 2026-10-16 (file date), third party, link not checked | none found | none found | no |
| [Retroid Pocket Flip 2](#retroid-pocket-flip-2) | Qualcomm Snapdragon 865 (SM8250) | Android, Linux | 1.0.0.311: only over the air or announced, no file found, from the maker | [1.0.0.117](https://github.com/TheGammaSqueeze/Retroid_Pocket_Stock_Firmware/releases/tag/Android13_RPFlip2_V1.0.0.117_20250329_081552_user), 2.4 GB (4 parts), third party | [ROCKNIX](https://rocknix.org/devices/retroid/retroid-pocket-flip2/), [Batocera](https://batocera.org/download), [Knulli](https://knulli.org/devices/goretroid/retroid-pocket-flip-2/), [Armada OS](https://armadaos.dev/devices/supported-devices/), [REG-Linux](https://reglinux.org/download/) (testing), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya), [pocknix-os](https://github.com/shuuri-labs/pocknix-os) | no |
| [Retroid Pocket Flip 3](#retroid-pocket-flip-3) | Qualcomm QCS8550 (Snapdragon 8 Gen 2 class) | Android | none found | none found | none found | no |
| [Retroid Pocket G2](#retroid-pocket-g2) | Qualcomm Snapdragon G2 Gen 2 | Android | 1.0.0.176: only over the air or announced, no file found, from the maker | none found | none found | no |
| [Retroid Pocket Mini](#retroid-pocket-mini) | Qualcomm Snapdragon 865 (SM8250) | Android, Linux | [1.0.0.310](https://github.com/TheGammaSqueeze/Retroid_Pocket_Stock_Firmware/releases/tag/Android10_RPMini_V1.0.0.310_20240926_181623_user): full package, 2.7 GB (4 parts), 2024-09-26 (file date), third party, link opens | [1.0.0.310](https://github.com/TheGammaSqueeze/Retroid_Pocket_Stock_Firmware/releases/tag/Android10_RPMini_V1.0.0.310_20240926_181623_user), 2.7 GB (4 parts), third party | [ROCKNIX](https://rocknix.org/devices/retroid/retroid-pocket-mini/), [Batocera](https://batocera.org/download), [Knulli](https://knulli.org/devices/goretroid/retroid-pocket-mini/), [Armada OS](https://armadaos.dev/devices/supported-devices/), [Armbian (community board file)](https://github.com/armbian/build/blob/main/config/boards/retroidpocket-rpmini.csc) (community), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya) | no |
| [Retroid Pocket Mini V2](#retroid-pocket-mini-v2) | Qualcomm Snapdragon 865 (SM8250) | Android, Linux | none found | none found | [ROCKNIX](https://github.com/ROCKNIX/distribution/releases/tag/20261202), [Batocera](https://batocera.org/download), [Knulli](https://knulli.org/devices/goretroid/retroid-pocket-mini-v2/), [Armada OS](https://armadaos.dev/devices/supported-devices/), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya) | no |
| [Retroid Pocket Nova](#retroid-pocket-nova) | Qualcomm QCS8550 (Snapdragon 8 Gen 2 class) | Android, Linux | none found | none found | [LineageOS (official)](https://wiki.lineageos.org/devices/RPN/), [ROCKNIX](https://rocknix.org/devices/retroid/retroid-pocket-nova/), [Batocera](https://batocera.org/download), [Armada OS](https://armadaos.dev/devices/supported-devices/), [Zaviya (formerly Unofficial SteamOS ARM Port)](https://github.com/hashtagbasit/Zaviya), [pocknix-os](https://github.com/shuuri-labs/pocknix-os) | official (`RPN`) |

### SJGAM

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [SJGAM M17](#sjgam-m17) | Rockchip RK3126C | Linux | none found | none found | [MinUI (listed as "M17")](https://github.com/shauninman/MinUI/releases) | no |
| [SJGAM M19](#sjgam-m19) | Rockchip RK3566 | Linux | none found | none found | [ROCKNIX port for board W19C-V02](https://github.com/dgateles/w19c) (community) | no |
| [SJGAM M21](#sjgam-m21) | N909 (name given in a review) | Linux | none found | none found | [MyMinUI](https://github.com/Turro75/MyMinUI) (community) | no |
| [SJGAM M22 / M22 Pro](#sjgam-m22-pro) | None | Linux | none found | none found | [MyMinUI](https://github.com/Turro75/MyMinUI) (community) | no |
| [SJGAM M27](#sjgam-m27) | Rockchip RK3188 | Android | [original dump, board R10 V2.3 (Android 4.4)](https://github.com/wisittheunknow-sys/Sjgam-m27-Unlock): full package, 331 MB, 2026-12-25 (file date), third party, link opens | [original dump, board R10 V2.3 (Android 4.4)](https://github.com/wisittheunknow-sys/Sjgam-m27-Unlock), 331 MB, third party | [Sjgam-m27-Unlock](https://github.com/wisittheunknow-sys/Sjgam-m27-Unlock) (community) | no |

### TrimUI

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [TrimUI Brick / Brick Hammer](#trimui-brick) | Allwinner A133P | Android, Linux | [1.1.1 (20251126)](https://github.com/trimui/firmware_brick/releases/download/v1.1.1-20251126/sd_recovery_BRICK_tg3040_v1.1.1_20251126.zip): full package, 2.02 GB, 2025-12-01, from the maker, link opens | [1.1.1 (20251126)](https://github.com/trimui/firmware_brick/releases/download/v1.1.1-20251126/sd_recovery_BRICK_tg3040_v1.1.1_20251126.zip), 2.02 GB | [GammaOS Nano (Android)](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v1.4.1-TRIMUIBRICK), [NextUI](https://github.com/LoveRetro/NextUI), [Knulli](https://knulli.org/devices/trimui/brick/), [MustardOS (muOS)](https://github.com/MustardOS/release/releases/tag/2612_SUPERNOVA), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0), [MinUI](https://github.com/shauninman/MinUI/releases), [oakMOSS](https://github.com/spruceUI/oakMOSS) (testing), [Bloom](https://github.com/Bloom-CFW/Bloom-Previews) (testing), [ChaOS](https://github.com/SkyWalker541/ChaOS), [CrossMix-OS](https://github.com/cizia64/CrossMix-OS) (testing), [NX Redux](https://github.com/nx-redux/nx-handheld), [PakUI](https://github.com/tenlevels/PakUI) (community), [TortOS](https://github.com/ericreinsmidt/TortOS), [ZyperOS](https://github.com/tarikbc/ZyperOS) | no |
| [TrimUI Brick Hammer Pro U](#trimui-brick-hammer-pro-u) | Qualcomm Snapdragon G2 Gen 1 (SM6450) | Android, Linux | [20261207.105831 (Android 15)](https://github.com/trimui/ota/releases/download/tg4070/trimui_tg4070_full_20261207.105831.zip): full package, 1.75 GB, 2026-12-07 (file date), from the maker, link opens | [20261207.105831 (Android 15)](https://github.com/trimui/ota/releases/download/tg4070/trimui_tg4070_full_20261207.105831.zip), 1.75 GB | [ROCKNIX (SM6450 image)](https://github.com/ROCKNIX/distribution/releases/tag/20261202) (testing), [GammaOS Nano](https://github.com/TheGammaSqueeze/GammaOSNext/releases) (testing) | no |
| [TrimUI Brick Pro](#trimui-brick-pro) | Allwinner A133P | Linux | [1.1.1 (20260717)](https://github.com/trimui/firmware_brickpro/releases/download/v1.1.1-20260717/sd_recovery_tg4040_brick_pro_v1.1.1_20260717.7z): full package, 154 MB, 2026-07-18, from the maker, link opens | [1.1.1 (20260717)](https://github.com/trimui/firmware_brickpro/releases/download/v1.1.1-20260717/sd_recovery_tg4040_brick_pro_v1.1.1_20260717.7z), 154 MB | [MustardOS (muOS)](https://github.com/MustardOS/release/releases/tag/2612_SUPERNOVA), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0), [NextUI](https://github.com/LoveRetro/NextUI), [Gizlet OS](https://github.com/gizlet/os), [Bloom](https://github.com/Bloom-CFW/Bloom-Previews) (testing), [ChaOS](https://github.com/SkyWalker541/ChaOS), [Knulli](https://github.com/knulli-cfw/knulli-linux/releases/tag/20260511) (testing), [NX Redux](https://github.com/nx-redux/nx-handheld), [ZyperOS](https://github.com/tarikbc/ZyperOS), [mosaik](https://github.com/diapolon/mosaik_cfw) | no |
| [TrimUI Model S](#trimui-model-s) | Allwinner F1C200S (inferred) | Linux | [0.108](http://www.trimui.com/download/Trimui_Factory_Recovery_model_S_dark_V0.108.7z): full package, from the maker, link **dead** | none found | [plumOS TRIMUI-S](https://github.com/game-de-it/plumOS-TRIMUI-S) (community), [MinUI Legacy](https://github.com/shauninman/MinUI-Legacy-Trimui-Model-S) (community), [DEDICATED OS](https://github.com/dedicated-os) | no |
| [TrimUI Smart](#trimui-smart) | None | Linux | [1.0.0 (20240510)](https://github.com/trimui/firmware_smart/releases/download/v1.0.0/sd_image_recovery_tg2040_trimui_smart_20240510.7z): full package, 73 MB, 2024-06-18, from the maker, link opens | [1.0.0 (20240510)](https://github.com/trimui/firmware_smart/releases/download/v1.0.0/sd_image_recovery_tg2040_trimui_smart_20240510.7z), 73 MB | [MinUI](https://github.com/shauninman/MinUI/releases), [PUMP](https://github.com/Rparadise-Team/PUMP) (community) | no |
| [TrimUI Smart Pro](#trimui-smart-pro) | Allwinner A133P | Android, Linux | [1.1.1 (20251128)](https://github.com/trimui/firmware_smartpro/releases/download/v1.1.1/sd_recovery_tg5040_smart_pro_v1.1.1_20251128.zip): full package, 2.02 GB, 2025-12-01, from the maker, link opens | [1.1.1 (20251128)](https://github.com/trimui/firmware_smartpro/releases/download/v1.1.1/sd_recovery_tg5040_smart_pro_v1.1.1_20251128.zip), 2.02 GB | [CrossMix-OS](https://github.com/cizia64/CrossMix-OS), [NextUI](https://github.com/LoveRetro/NextUI), [Knulli](https://knulli.org/devices/trimui/smart-pro/), [MustardOS (muOS)](https://github.com/MustardOS/release/releases/tag/2612_SUPERNOVA), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0), [MinUI](https://github.com/shauninman/MinUI/releases), [GammaOS Core Beta 3 (Android 13)](https://github.com/TheGammaSqueeze/GammaOSCore/releases/tag/beta3_a133p) (testing), [NX Redux](https://github.com/nx-redux/nx-handheld) (testing), [RG OS](https://github.com/RGOS-CFW/RGOS), [ZyperOS](https://github.com/tarikbc/ZyperOS), [mosaik](https://github.com/diapolon/mosaik_cfw) | no |
| [TrimUI Smart Pro S](#trimui-smart-pro-s) | Allwinner A523/T527 class | Linux | 1.0.2 (20260202): type not stated, 373 MB, 2026-07-28 (file date), third party | [1.0.1 (20251218)](https://github.com/trimui/firmware_smartpro_s/releases/download/v1.0.1/sd_recovery_tg5050_smart_pro_S_v1.0.1_20251218.7z), 298 MB | [Knulli](https://github.com/knulli-cfw/knulli-linux/releases/tag/20260511), [MustardOS (muOS)](https://github.com/MustardOS/release/releases/tag/2612_SUPERNOVA), [NextUI](https://github.com/LoveRetro/NextUI), [spruceOS](https://github.com/spruceUI/spruceOS/releases/tag/v4.7.0), [CrossMix-OS](https://github.com/cizia64/CrossMix-OS) (testing), [NX Redux](https://github.com/nx-redux/nx-handheld), [REG-Linux](https://reglinux.org/download/), [ZyperOS](https://github.com/tarikbc/ZyperOS) | no |

### unbranded

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [GB300](#unbranded-gb300) | HCSEMI (MIPS) | Other | V2: full package, 22 MB, 2024-08-25 (file date), third party | none found | [multicore](https://github.com/madcock/sf2000_multicore_cores) (community), [FrogUI](https://github.com/tzubertowski/FrogUI) (community) | no |
| [H36S](#unbranded-h36s) | Allwinner A133 class | Linux | none found | none found | [MustardOS (muOS, early support)](https://github.com/MustardOS/release/releases/tag/2612_SUPERNOVA) (testing) | no |
| [K36 and other R36S clones with EmuELEC ("EE clones")](#unbranded-ee-clones) | Rockchip RK3326 | Linux | none found | none found | [ROCKNIX](https://rocknix.org/devices/unbranded/EE-clones/), [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [Batocera](https://batocera.org/download), [ArkOS-K36 (archived)](https://github.com/AeolusUX/ArkOS-K36) (community), [UnofficialOS (RK3326-CLONE image)](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624) | no |
| [LDK Game](#unbranded-ldk) | Ingenic JZ4760 | Linux | none found | none found | [RetroFW 2.3](https://github.com/retrofw/retrofw.github.io/releases/tag/v2.3) | no |
| [R33S](#unbranded-r33s) | Rockchip RK3326 | Linux | none found | none found | [ROCKNIX](https://rocknix.org/devices/unbranded/game-console-r33s/), [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [Batocera](https://batocera.org/download), [ArkOS-R3XS (discontinued)](https://github.com/AeolusUX/ArkOS-R3XS) (community), [JELOS](https://github.com/JustEnoughLinuxOS/distribution), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624) | no |
| [R36S / R35S](#unbranded-r36s) | Rockchip RK3326 | Linux | none found | none found | [ROCKNIX](https://rocknix.org/devices/unbranded/game-console-r35s-r36s/), [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [dArkOSRE-R36](https://github.com/southoz/dArkOSRE-R36) (community), [Knulli](https://github.com/knulli-cfw/knulli-linux/releases/tag/20260511), [Batocera](https://batocera.org/download), [ArkOS-R3XS (discontinued)](https://github.com/AeolusUX/ArkOS-R3XS) (community), [PAN4ELEC](https://github.com/Kegg1701/P4ELEC) (community), [MyMinUI](https://github.com/Turro75/MyMinUI) (community), [Gizlet OS](https://github.com/gizlet/os) (testing), [AmberELEC](https://github.com/AmberELEC/AmberELEC) (testing), [JELOS](https://github.com/JustEnoughLinuxOS/distribution), [UnofficialOS](https://github.com/RetroGFX/UnofficialOS/releases/tag/20260624), [ZyperOS](https://github.com/tarikbc/ZyperOS), [dArkOSen](https://github.com/djparentx/dArkOSen-R36S) | no |
| [R36S Plus / R36 Plus](#unbranded-r36s-plus) | Rockchip RK3326 | Linux | none found | none found | [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [ArkOS-R3XS (discontinued)](https://github.com/AeolusUX/ArkOS-R3XS) (community), [dArkOSRE-R36](https://github.com/southoz/dArkOSRE-R36) (testing), [MyMinUI](https://github.com/Turro75/MyMinUI) (community), [plumOS-R36Plus](https://github.com/game-de-it/plumOS-R36Plus) (testing), [ZyperOS](https://github.com/tarikbc/ZyperOS), [dArkOSen](https://github.com/djparentx/dArkOSen-R36S) | no |
| [R36SX and other MIPS devices sold as R36S (SF3000, GB350, M37 Pro)](#unbranded-r36sx) | Hichip MIPS | Linux | none found | none found | [TreeFrogUI](https://github.com/tzubertowski/TreeFrogUI) (community), [X7 Game](https://github.com/MarsInsanity/X7Game) (testing) | no |
| [RS-97](#unbranded-rs-97) | Ingenic JZ4760 | Linux | none found | none found | [RetroFW 2.3](https://github.com/retrofw/retrofw.github.io/releases/tag/v2.3) | no |

### XiFan

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [XiFan DC35V](#xifan-dc35v) | Rockchip RK3326 | Linux | [EmuELEC 20251028](https://github.com/handheld520/XiFan-DC35V/releases/download/20251030/dc35v-EMMC-es-r-20251028.img): full package, 1.12 GB, 2025-10-30 (file date), from the maker, link opens | [EmuELEC 20251028](https://github.com/handheld520/XiFan-DC35V/releases/download/20251030/dc35v-EMMC-es-r-20251028.img), 1.12 GB | [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [ROCKNIX](https://rocknix.org/devices/unbranded/EE-clones/) (community) (inferred), [Gizlet OS](https://github.com/gizlet/os) (testing) | no |
| [XiFan DC40V](#xifan-dc40v) | Rockchip RK3326 | Linux | [EmuELEC 20251028](https://github.com/handheld520/XiFan-40V/releases/download/20251030/dc40v_es_r_emmc_20251028.img): full package, 2025-10-28 (file date), from the maker, link **dead** | none found | [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [ROCKNIX](https://rocknix.org/devices/unbranded/EE-clones/) (community) (inferred) | no |
| [XiFan DC45V](#xifan-dc45v) | Rockchip RK3326 | Linux | [EmuELEC 20261127](https://github.com/handheld520/XiFan-DC45V/releases/download/20260316/grc803_dc45v_es_r_emmc_20261127.img): full package, 1.38 GB, 2026-12-11 (file date), from the maker, link opens | [EmuELEC 20261127](https://github.com/handheld520/XiFan-DC45V/releases/download/20260316/grc803_dc45v_es_r_emmc_20261127.img), 1.38 GB | [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [ROCKNIX](https://rocknix.org/devices/unbranded/EE-clones/) (community) (inferred), [Batocera 45](https://batocera.org/download) (testing) | no |
| [XiFan F35V](#xifan-f35v) | Rockchip RK3326 (inferred) | Linux | [EmuELEC 20251028](https://github.com/handheld520/XiFan-F35V/releases/download/20251030/F35V-EMMC-es-r-20251028.img): full package, 2025-10-28 (file date), from the maker, link **dead** | none found | [ROCKNIX](https://rocknix.org/devices/unbranded/EE-clones/) (community) (inferred) | no |
| [XiFan MINI40](#xifan-mini40) | Rockchip RK3326 | Linux | [EmuELEC 20251231](https://github.com/handheld520/XiFan-MINI40/releases/download/20260201/S0945_RF35MG_YP2025120024_Mymini40_61beee_Dirty_20251231_EMMC_update.img.gz): full package, 1.05 GB, 2026-02-01 (file date), from the maker, link opens | [EmuELEC 20251231](https://github.com/handheld520/XiFan-MINI40/releases/download/20260201/S0945_RF35MG_YP2025120024_Mymini40_61beee_Dirty_20251231_EMMC_update.img.gz), 1.05 GB | [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [ROCKNIX](https://rocknix.org/devices/unbranded/EE-clones/) (community) (inferred) | no |
| [XiFan MyMini](#xifan-mymini) | Rockchip RK3326 | Linux | [EmuELEC 20260130](https://github.com/handheld520/Mymini/releases/download/20260202/XFMYMINI-V1-B703_ac3b5d_Dirty_20260130_EMMC_update.img.gz): full package, 1.05 GB, 2026-02-02 (file date), from the maker, link opens | [EmuELEC 20260130](https://github.com/handheld520/Mymini/releases/download/20260202/XFMYMINI-V1-B703_ac3b5d_Dirty_20260130_EMMC_update.img.gz), 1.05 GB | [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [ROCKNIX](https://rocknix.org/devices/unbranded/EE-clones/) (community) (inferred) | no |
| [XiFan NGP45HT](#xifan-ngp45ht) | Rockchip RK3562 | Linux | [EmuELEC 20261110](https://github.com/handheld520/XiFan-NGP45HT/releases/download/20261114/NGP45HT_ee_20261110.img): full package, 1.75 GB, 2026-11-14 (file date), from the maker, link opens | [EmuELEC 20261110](https://github.com/handheld520/XiFan-NGP45HT/releases/download/20261114/NGP45HT_ee_20261110.img), 1.75 GB | [dArkOS4RK3562](https://github.com/llj503/dArkOS4RK3562) | no |
| [XiFan R36 Max](#xifan-r36max) | Rockchip RK3326 | Linux | [EmuELEC 20250912](https://github.com/handheld520/XiFan-R36Max/releases/download/20250927/XFR36MAX-V1-B703_RF3536K4KA_YP2024080072_84fba1_20250912_EMMC_update.img.gz): full package, 1.04 GB, 2025-09-27 (file date), from the maker, link opens | [EmuELEC 20250912](https://github.com/handheld520/XiFan-R36Max/releases/download/20250927/XFR36MAX-V1-B703_RF3536K4KA_YP2024080072_84fba1_20250912_EMMC_update.img.gz), 1.04 GB | [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [ROCKNIX](https://rocknix.org/devices/unbranded/EE-clones/) (inferred), [ArkOS-K36 (archived)](https://github.com/AeolusUX/ArkOS-K36) (community) | no |
| [XiFan R36 Max 2](#xifan-r36max-2) | Rockchip RK3326 | Linux | [EmuELEC 20261120](https://github.com/handheld520/XiFan-R36MAX-2/releases/download/20260316/grc803_r36max2_es_r_emmc_20261120.img): full package, 1.38 GB, 2026-12-11 (file date), from the maker, link opens | [EmuELEC 20261120](https://github.com/handheld520/XiFan-R36MAX-2/releases/download/20260316/grc803_r36max2_es_r_emmc_20261120.img), 1.38 GB | [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [ROCKNIX](https://rocknix.org/devices/unbranded/EE-clones/) (community) (inferred), [Batocera 45](https://batocera.org/download) (testing), [Gizlet OS](https://github.com/gizlet/os) (testing) | no |
| [XiFan R36 Pro](#xifan-r36pro) | Rockchip RK3326 | Linux | [EmuELEC 20250911](https://github.com/handheld520/XiFan-R36Pro/releases/download/20250927/XFR36PRO-V1-B703_RF3536K3KA_ZED2024080062_67fc1b_20250911_EMMC_update.img.gz): full package, 1.04 GB, 2025-09-27 (file date), from the maker, link opens | [EmuELEC 20250911](https://github.com/handheld520/XiFan-R36Pro/releases/download/20250927/XFR36PRO-V1-B703_RF3536K3KA_ZED2024080062_67fc1b_20250911_EMMC_update.img.gz), 1.04 GB | [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [ROCKNIX](https://rocknix.org/devices/unbranded/EE-clones/) (inferred), [ArkOS-K36 (archived)](https://github.com/AeolusUX/ArkOS-K36) (community) | no |
| [XiFan RF35H](#xifan-rf35h) | Rockchip RK3326 | Linux | [EmuELEC 20251231](https://github.com/handheld520/XiFan-RF35H/releases/download/20260201/XFRF35H-V1-B703-WIFI_70458d_20251231_EMMC_update.img.gz): full package, 1.06 GB, 2026-02-01 (file date), from the maker, link opens | [EmuELEC 20251231](https://github.com/handheld520/XiFan-RF35H/releases/download/20260201/XFRF35H-V1-B703-WIFI_70458d_20251231_EMMC_update.img.gz), 1.06 GB | [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [ROCKNIX](https://rocknix.org/devices/unbranded/EE-clones/) (community) (inferred) | no |
| [XiFan RF40H](#xifan-rf40h) | Rockchip RK3326 | Linux | [EmuELEC 20251231](https://github.com/handheld520/XiFan-RF40H/releases/download/20260201/XFRF40H-V1-B703-WIFI_7fe707_20251231_EMMC_update.img.gz): full package, 1.05 GB, 2026-02-01 (file date), from the maker, link opens | [EmuELEC 20251231](https://github.com/handheld520/XiFan-RF40H/releases/download/20260201/XFRF40H-V1-B703-WIFI_7fe707_20251231_EMMC_update.img.gz), 1.05 GB | [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [ROCKNIX](https://rocknix.org/devices/unbranded/EE-clones/) (community) (inferred) | no |
| [XiFan RF45H](#xifan-rf45h) | Rockchip RK3326 | Linux | [EmuELEC 20261113](https://github.com/handheld520/XiFan-RF45H/releases/download/20261114/XFRF45H-XFH8-3-U1-IT-EMMC-20261113.img): full package, 1.38 GB, 2026-11-14 (file date), from the maker, link opens | [EmuELEC 20261113](https://github.com/handheld520/XiFan-RF45H/releases/download/20261114/XFRF45H-XFH8-3-U1-IT-EMMC-20261113.img), 1.38 GB | [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [ROCKNIX](https://rocknix.org/devices/unbranded/EE-clones/) (community) (inferred) | no |
| [XiFan RF45V](#xifan-rf45v) | Rockchip RK3326 | Linux | [EmuELEC 20261127](https://github.com/handheld520/XiFan-RF45V/releases/download/20260316/grc803_rf45v_es_r_emmc_20261127.img): full package, 1.38 GB, 2026-12-11 (file date), from the maker, link opens | [EmuELEC 20261127](https://github.com/handheld520/XiFan-RF45V/releases/download/20260316/grc803_rf45v_es_r_emmc_20261127.img), 1.38 GB | [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [ROCKNIX](https://rocknix.org/devices/unbranded/EE-clones/) (community) (inferred) | no |
| [XiFan XF35H](#xifan-xf35h) | Rockchip RK3326 | Linux | [EmuELEC 20250911](https://github.com/handheld520/XiFan-XF35H/releases/download/20250926/XF35H-V1-B703_dce6cd_20250911_EMMC_update.img.gz): full package, 1.04 GB, 2025-09-26 (file date), from the maker, link opens | [EmuELEC 20250911](https://github.com/handheld520/XiFan-XF35H/releases/download/20250926/XF35H-V1-B703_dce6cd_20250911_EMMC_update.img.gz), 1.04 GB | [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [ROCKNIX](https://rocknix.org/devices/unbranded/EE-clones/) (community) (inferred) | no |
| [XiFan XF40H](#xifan-xf40h) | Rockchip RK3326 | Linux | [EmuELEC 20250908](https://github.com/handheld520/XiFan-XF40H/releases/download/0927/XF40H-V1-B703_44695c_Dirty_20250908_EMMC_update.img.gz): full package, 1.03 GB, 2025-09-26 (file date), from the maker, link opens | [EmuELEC 20250908](https://github.com/handheld520/XiFan-XF40H/releases/download/0927/XF40H-V1-B703_44695c_Dirty_20250908_EMMC_update.img.gz), 1.03 GB | [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [ROCKNIX](https://rocknix.org/devices/unbranded/EE-clones/) (community) (inferred) | no |
| [XiFan XF40V](#xifan-xf40v) | Rockchip RK3326 | Linux | [EmuELEC 20251028](https://github.com/handheld520/XiFan-XF40V/releases/download/20251030/xf40v_es_r_emmc_20251028.img): full package, 1.12 GB, 2025-10-30 (file date), from the maker, link opens | [EmuELEC 20251028](https://github.com/handheld520/XiFan-XF40V/releases/download/20251030/xf40v_es_r_emmc_20251028.img), 1.12 GB | [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [ROCKNIX](https://rocknix.org/devices/unbranded/EE-clones/) (community) (inferred) | no |
| [XiFan XF43](#xifan-xf43) | None | Linux | [EmuELEC 20250508](https://github.com/handheld520/XiFan-XF43/releases/download/20250508/XF43_V8_Y043-20250508-emmc.img): full package, 1.38 GB, 2025-05-22 (file date), from the maker, link opens | [EmuELEC 20250508](https://github.com/handheld520/XiFan-XF43/releases/download/20250508/XF43_V8_Y043-20250508-emmc.img), 1.38 GB | none found | no |
| [XiFan XF45V](#xifan-xf45v) | Rockchip RK3326 | Linux | [EmuELEC 20261123](https://github.com/handheld520/XiFan-XF45V/releases/download/20260316/grc803_xf45v_es_r_emmc_20261123.img): full package, 1.38 GB, 2026-12-11 (file date), from the maker, link opens | [EmuELEC 20261123](https://github.com/handheld520/XiFan-XF45V/releases/download/20260316/grc803_xf45v_es_r_emmc_20261123.img), 1.38 GB | [ArkOS4Clone / dArkOS4Clone](https://github.com/lcdyk0517/arkos4clone), [ROCKNIX](https://rocknix.org/devices/unbranded/EE-clones/) (community) (inferred), [Batocera 45](https://batocera.org/download) (testing) | no |

### ZPG

| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |
|---|---|---|---|---|---|---|
| [ZPG A1 Unicorn](#zpg-a1-unicorn) | MediaTek Helio G99 | Android | none found | none found | [GammaOS Next](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.0.0-ZPGA1UNICORN) | no |

## Not researched yet

Custom firmware projects name these too. Nobody has looked for their original firmware, so this is not a finding that none exists.

| Device | Chip | Custom firmware that names it |
|---|---|---|
| AISLPC K36S | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| AISLPC Pocket AIS | Rockchip RK3562 | dArkOS4RK3562, spruceOS, Z4OS |
| AISLPC R36T | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| AISLPC R36T Max | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| AISLPC RG43H | Rockchip RK3562 | dArkOS for RG52 Mini, dArkOS4RK3562 |
| AISLPC RG43V | Rockchip RK3562 | dArkOS4RK3562 |
| AISLPC RG52 Mini | Rockchip RK3562 | dArkOS for RG52 Mini, dArkOS4RK3562 |
| Anbernic RG280 | Ingenic JZ4770 | Adam image |
| Anbernic Win600 | AMD x86-64 | Batocera, UnofficialOS, JELOS |
| AYANEO 2 | AMD x86-64 | ROCKNIX, UnofficialOS, JELOS |
| AYANEO 2021 | AMD x86-64 | ROCKNIX |
| AYANEO 2021 Pro | AMD x86-64 | ROCKNIX |
| AYANEO 2S | AMD x86-64 | ROCKNIX, Batocera, UnofficialOS, JELOS |
| AYANEO Air | AMD x86-64 | ROCKNIX, UnofficialOS, JELOS |
| AYANEO Air Plus | AMD x86-64 | ROCKNIX, Batocera, UnofficialOS, JELOS |
| AYANEO Air Pro | AMD x86-64 | ROCKNIX, UnofficialOS, JELOS |
| AYANEO Founder | AMD x86-64 | ROCKNIX |
| AYANEO Geek | AMD x86-64 | ROCKNIX |
| AYANEO Next | AMD x86-64 | ROCKNIX |
| AYANEO Next Advance | AMD x86-64 | ROCKNIX |
| AYANEO Next Pro | AMD x86-64 | ROCKNIX |
| AYANEO Retro Power | AMD x86-64 | ROCKNIX |
| AYN Loki Max | AMD x86-64 | ROCKNIX, UnofficialOS, JELOS |
| AYN Loki Mini Pro | AMD x86-64 | ROCKNIX, Batocera |
| CB408 | not known | GammaOS Core |
| CoolBoy RS16 | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| FunnyPlaying Retro Pixel Pocket | not known | Bloom |
| Game Console O30S | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| Game Console R35S | Rockchip RK3326 | ROCKNIX, AmberELEC, ArkOS, ArkOS-R3XS, UnofficialOS, JELOS |
| Game Console R36 Max | Rockchip RK3326 | dArkOSRE-R36 |
| Game Console R36H | Rockchip RK3326 | ArkOS-R3XS, dArkOSRE-R36, dArkOSen, ArkOS4Clone / dArkOS4Clone, MyMinUI, ZyperOS |
| Game Console R36H ProMax | Rockchip RK3326 | dArkOSen, ArkOS4Clone / dArkOS4Clone |
| Game Console R36XX | Rockchip RK3326 | dArkOSRE-R36, ArkOS4Clone / dArkOS4Clone, ZyperOS |
| Game Console R40XX | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| Game Console R40XX ProMax | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| Game Console R45H | Rockchip RK3326 | ArkOS-R3XS, ArkOS4Clone / dArkOS4Clone, UnofficialOS |
| Game Console R46H | Rockchip RK3326 | ArkOS-R3XS, ArkOS4Clone / dArkOS4Clone, UnofficialOS |
| Game Console R50H | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| Game Console R50S | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| GUSGU H7 | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| HG36 | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| Kinhank K36 | Rockchip RK3326 | ROCKNIX, ArkOS4Clone / dArkOS4Clone, ZyperOS, UnofficialOS |
| L35 | not known | MustardOS (muOS) |
| Lenovo GO2 | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| MiniLoong Pocket 1 | Rockchip RK3566/RK3568 | dArkOS, Bloom, spruceOS, dArkMoss, REG-Linux |
| Nintendo Switch Lite | not known | LineageOS (official) |
| Nintendo Switch OLED | not known | LineageOS (official) |
| PocketGo S30 | Allwinner A33 | REG-Linux |
| Powkiddy PS5000 | Rockchip RK3128 | Knulli, Batocera (older images: v42, v39, v35, v34) |
| Powkiddy PS7000 | Rockchip RK3128 | Knulli, Batocera (older images: v42, v39, v35, v34) |
| Powkiddy Q20 Mini | Allwinner F1C100S/F1C500S | MiyooCFW |
| Powkiddy RGB10 Max 1 | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| Powkiddy RGB10 Max 2 | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| Powkiddy RGB10s | Rockchip RK3326 | ArkOS |
| Powkiddy RGB20 | Rockchip RK3326 | ArkOS |
| Powkiddy V10 | Rockchip RK3326 | MustardOS (muOS), ArkOS, ArkOS4Clone / dArkOS4Clone, MyMinUI, spruceOS, dArkMoss, UnofficialOS |
| Powkiddy V90 | Allwinner F1C100S/F1C500S | MiyooCFW |
| Q36 Mini | not known | FunKey-OS (DrUm78) |
| R36S clone, GA36-MB board | Allwinner A33 | Debianator |
| R36S clone, HC16E3100V20 board (R36S V2.7) | HiChip E3100 | NZEUS Deck |
| R36S clones on RK3326 (G80C, G80CA, G80D, Soy Sauce, V12, V20 boards) | Rockchip RK3326 | dArkOSRE-R36, dArkOSen, ArkOS4Clone / dArkOS4Clone, ZyperOS, NZEUS Deck |
| R39S | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| R40S | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| Retro Lite CM5 | Rockchip RK3588 | ROCKNIX |
| RetroBox P1 | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| RetrOLED CM5 | Rockchip RK3588 | ROCKNIX |
| RG36 | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| RG36 Pro | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| RK2020 | Rockchip RK3326 | ArkOS, plumOS |
| RX6H | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| Sup M3 | Allwinner F1C100S/F1C500S | MiyooCFW |
| SZDiiER D007 Plus | Rockchip RK3326 | AmberELEC, ArkOS4Clone / dArkOS4Clone |
| SZDiiER Dr28S | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| T16 Max | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| U8 | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| UDT R36 Ultra | Rockchip RK3326 | dArkOSRE-R36, ArkOS4Clone / dArkOS4Clone, ZyperOS |
| UDT R36 UltraX | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| XGB36 | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| XiFan NGP45H | Rockchip RK3562 | Z4OS |
| XiFan RF55H | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| XiFan XF28 | Rockchip RK3326 | ArkOS4Clone / dArkOS4Clone |
| XiFan XF55H | Rockchip RK3562 | dArkOS4RK3562 |
| XYC Q8 | Allwinner F1C100S/F1C500S | MiyooCFW |
| YMC A10 Mini | Rockchip RK3326 | dArkOS, ArkOS4Clone / dArkOS4Clone, spruceOS, dArkMoss, UnofficialOS |
| AOKZOE A1 Pro (handheld PC) | x86-64 | UnofficialOS, JELOS |
| ASUS ROG Ally (handheld PC) | x86-64 | Batocera |
| ASUS ROG Ally X (handheld PC) | x86-64 | Batocera |
| GPD Win 4 (handheld PC) | x86-64 | UnofficialOS, JELOS |
| GPD Win Max 2 (handheld PC) | x86-64 | Batocera, UnofficialOS, JELOS |
| Lenovo Legion Go (handheld PC) | x86-64 | Batocera |
| Lenovo Legion Go S (handheld PC) | x86-64 | Batocera |
| MSI Claw A1M (handheld PC) | x86-64 | Batocera |
| OneXPlayer X1 Pro (handheld PC) | x86-64 | Batocera |
| Valve Steam Deck LCD (handheld PC) | x86-64 | Batocera |
| Valve Steam Deck OLED (handheld PC) | x86-64 | Batocera |

## Details

<a id="abxylute-e1"></a>
### abxylute E1

`abxylute-e1`, not confirmed

- No original firmware found.
- Note: No original firmware found (searched: the maker's site, web search). No custom firmware found.

<a id="abxylute-one"></a>
### abxylute One

`abxylute-one`, not confirmed

- No original firmware found.
- Note: No original firmware found (searched: the maker's site, GitHub, web search). Only a project for root access exists (https://github.com/karl0ss/abxylute-one-root), no custom firmware.

<a id="abxylute-one-pro"></a>
### abxylute One Pro

`abxylute-one-pro`, MediaTek Genio 510

- Android: version not stated: only over the air or announced, no file found, from the maker. [Page](https://abxylute.com/blogs/weekly-blog/new-update-for-your-one-pro). The page describes an update installed on the device and names no version or date.
- Note: No firmware package found (searched: the maker's site, web search). No custom firmware found.

<a id="anbernic-rg28xx"></a>
### Anbernic RG28XX

`anbernic-rg28xx`, Allwinner H700

- Linux: [1.1.3](https://anbernic.com/pages/system-update): full package, 2.2 GB, 2026-05-26, from the maker, link not checked. Date taken from the package name; 16 GB card image without games. This card image may include games: only the page that links it is named.
- Linux: [1.1.3](https://anbernic.com/pages/system-update): full package, 13.17 GB, 2026-05-26, from the maker, link not checked. 32 GB card image in five parts on WeTransfer; date taken from the package name. This card image may include games: only the page that links it is named.
- Chip firmware for a Linux build: ROCKNIX boots the H700 without vendor blobs (U-Boot v2026.01 and Trusted Firmware-A 2.12.0, both built from source); the Wi-Fi/Bluetooth chip RTL8821CS uses rtw88/rtw8821c_fw.bin, rtl_bt/rtl8821cs_fw.bin and rtl_bt/rtl8821cs_config.bin from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309); the screen set-up files panels/anbernic,*.panel are in the ROCKNIX repository (https://github.com/ROCKNIX/distribution, projects/ROCKNIX/packages/linux-firmware/kernel-firmware/extra-firmware/panels).
- Note: A 64 GB image is only available from Anbernic customer service. Batocera has separate builds for LPDDR3 and LPDDR4 units. Knulli warns that its 20250813 release does not boot on newer hardware revisions.

<a id="anbernic-rg34xx"></a>
### Anbernic RG34XX

`anbernic-rg34xx`, Allwinner H700

- Linux: [1.0.6](https://anbernic.com/pages/system-update): full package, 2.3 GB, 2026-05-26, from the maker, link opens. Date taken from the package name; 16 GB card image without games. This card image may include games: only the page that links it is named.
- Chip firmware for a Linux build: ROCKNIX boots the H700 without vendor blobs (U-Boot v2026.01 and Trusted Firmware-A 2.12.0, both built from source); the Wi-Fi/Bluetooth chip RTL8821CS uses rtw88/rtw8821c_fw.bin, rtl_bt/rtl8821cs_fw.bin and rtl_bt/rtl8821cs_config.bin from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309); the screen set-up files panels/anbernic,*.panel are in the ROCKNIX repository (https://github.com/ROCKNIX/distribution, projects/ROCKNIX/packages/linux-firmware/kernel-firmware/extra-firmware/panels).
- Note: A 64 GB image is only available from Anbernic customer service. Batocera has separate builds for LPDDR3 and LPDDR4 units. Knulli warns that its 20250813 release does not boot on newer hardware revisions.

<a id="anbernic-rg34xx-sp"></a>
### Anbernic RG34XXSP

`anbernic-rg34xx-sp`, Allwinner H700

- Linux: [1.0.6](https://anbernic.com/pages/system-update): full package, 2.3 GB, 2026-05-26, from the maker, link opens. Date taken from the package name; 16 GB card image without games. This card image may include games: only the page that links it is named.
- Chip firmware for a Linux build: ROCKNIX boots the H700 without vendor blobs (U-Boot v2026.01 and Trusted Firmware-A 2.12.0, both built from source); the Wi-Fi/Bluetooth chip RTL8821CS uses rtw88/rtw8821c_fw.bin, rtl_bt/rtl8821cs_fw.bin and rtl_bt/rtl8821cs_config.bin from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309); the screen set-up files panels/anbernic,*.panel are in the ROCKNIX repository (https://github.com/ROCKNIX/distribution, projects/ROCKNIX/packages/linux-firmware/kernel-firmware/extra-firmware/panels).
- Note: A 64 GB image is only available from Anbernic customer service. Two screen revisions exist (original and v2 panel); ROCKNIX has device files and Batocera has builds for both. Knulli warns that its 20250813 release does not boot on newer hardware revisions.

<a id="anbernic-rg35xx-2024"></a>
### Anbernic RG35XX 2024

`anbernic-rg35xx-2024`, Allwinner H700

- Linux: 1.2.4 (inferred): type not stated, 2026-05-22, from the maker. [Page](https://github.com/cbepx-me/Anbernic-H700-RG-xx-StockOS-Modification). Version inferred: the third-party Stock OS Mod image is named RG35XX+-P-V1.2.4-BASE-20260522, so it is built on this stock version. No link to the unmodified image was found.
- Linux: 1.2.3 (inferred): full package, 2025-12-25, from the maker. [Page](https://win.anbernic.com/download_data/668.html). Known only from a web search result that names RG35XX+-P-V1.2.3-EN16GB-251225; the maker's page was not opened.
- Chip firmware for a Linux build: ROCKNIX boots the H700 without vendor blobs (U-Boot v2026.01 and Trusted Firmware-A 2.12.0, both built from source); the Wi-Fi/Bluetooth chip RTL8821CS uses rtw88/rtw8821c_fw.bin, rtl_bt/rtl8821cs_fw.bin and rtl_bt/rtl8821cs_config.bin from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309); the screen set-up files panels/anbernic,*.panel are in the ROCKNIX repository (https://github.com/ROCKNIX/distribution, projects/ROCKNIX/packages/linux-firmware/kernel-firmware/extra-firmware/panels).
- Note: Anbernic treats this model together with the RG35XX Plus; the shared section on its update page holds no version and no link. Not the same device as the first RG35XX. Knulli uses its RG35XX Plus image. Screen revisions exist (original and rev6 panel). Knulli warns that its 20250813 release does not boot on newer hardware revisions.

<a id="anbernic-rg35xx"></a>
### Anbernic RG35XX (2022/2023, first model)

`anbernic-rg35xx`, Actions ATM7039S (inferred)

- Linux: 20231014: full package, 2023-10-14, from the maker. [Page](https://anbernic.com/pages/system-update). Dual system 64 GB; Anbernic gives the link only through customer service.
- Linux: [230309](https://drive.google.com/drive/folders/1HfGCxkratM_zYiYfGWCrHZ1AynO3hIwU): full package, 312 MB, 2023-03-09, from the maker, link opens. [Page](https://github.com/shauninman/MinUI-Legacy-RG35XX/releases/tag/stock-tf1-20230309). File 35XX-64GB230309EN.rar in a Drive folder the MinUI project calls the official image; the maker's own page no longer links it.
- Note: Not the RG35XX 2024 or Plus, which have an Allwinner H700. Chip not checked on a page. The GarlicOS page refused an automated check; a news article confirms GarlicOS started on this model. Knulli names the model in its menu but offers no package. The Koriki main project now supports only Miyoo Mini devices; the RG35XX version ended with v1.0.2 (December 2023).

<a id="anbernic-rg35xx-h"></a>
### Anbernic RG35XX H

`anbernic-rg35xx-h`, Allwinner H700

- Linux: [1.2.4](https://anbernic.com/pages/system-update): full package, 2.3 GB, 2026-05-22, from the maker, link opens. Date taken from the file name (260522); the maker's page says 260526. 16 GB card image without games. This card image may include games: only the page that links it is named.
- Chip firmware for a Linux build: ROCKNIX boots the H700 without vendor blobs (U-Boot v2026.01 and Trusted Firmware-A 2.12.0, both built from source); the Wi-Fi/Bluetooth chip RTL8821CS uses rtw88/rtw8821c_fw.bin, rtl_bt/rtl8821cs_fw.bin and rtl_bt/rtl8821cs_config.bin from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309); the screen set-up files panels/anbernic,*.panel are in the ROCKNIX repository (https://github.com/ROCKNIX/distribution, projects/ROCKNIX/packages/linux-firmware/kernel-firmware/extra-firmware/panels).
- Note: A 64 GB image is only available from Anbernic customer service. Contradiction: Anbernic's page labels this version 260526, while the folder and file are named 260522. Screen revisions exist (original and rev6 panel). Knulli warns that its 20250813 release does not boot on newer hardware revisions.

<a id="anbernic-rg35xx-plus"></a>
### Anbernic RG35XX Plus

`anbernic-rg35xx-plus`, Allwinner H700

- Linux: 1.2.4 (inferred): type not stated, 2026-05-22, from the maker. [Page](https://github.com/cbepx-me/Anbernic-H700-RG-xx-StockOS-Modification). Version inferred: the third-party Stock OS Mod image is named RG35XX+-P-V1.2.4-BASE-20260522, so it is built on this stock version. No link to the unmodified image was found.
- Linux: 1.2.3 (inferred): full package, 2025-12-25, from the maker. [Page](https://win.anbernic.com/download_data/668.html). Known only from a web search result that names RG35XX+-P-V1.2.3-EN16GB-251225; the maker's page was not opened.
- Chip firmware for a Linux build: ROCKNIX boots the H700 without vendor blobs (U-Boot v2026.01 and Trusted Firmware-A 2.12.0, both built from source); the Wi-Fi/Bluetooth chip RTL8821CS uses rtw88/rtw8821c_fw.bin, rtl_bt/rtl8821cs_fw.bin and rtl_bt/rtl8821cs_config.bin from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309); the screen set-up files panels/anbernic,*.panel are in the ROCKNIX repository (https://github.com/ROCKNIX/distribution, projects/ROCKNIX/packages/linux-firmware/kernel-firmware/extra-firmware/panels).
- Note: Anbernic's update page has a section 'RG35XX 2024 Version / RG35XX PLUS', but it holds no version and no link. Screen revisions exist (original and rev6 panel). Knulli warns that its 20250813 release does not boot on newer hardware revisions.

<a id="anbernic-rg35xx-pro"></a>
### Anbernic RG35XX Pro

`anbernic-rg35xx-pro`, Allwinner H700

- Linux: [1.0.5](https://anbernic.com/pages/system-update): full package, 2.3 GB, 2026-05-22, from the maker, link opens. Date taken from the package name; 16 GB card image without games. This card image may include games: only the page that links it is named.
- Chip firmware for a Linux build: ROCKNIX boots the H700 without vendor blobs (U-Boot v2026.01 and Trusted Firmware-A 2.12.0, both built from source); the Wi-Fi/Bluetooth chip RTL8821CS uses rtw88/rtw8821c_fw.bin, rtl_bt/rtl8821cs_fw.bin and rtl_bt/rtl8821cs_config.bin from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309); the screen set-up files panels/anbernic,*.panel are in the ROCKNIX repository (https://github.com/ROCKNIX/distribution, projects/ROCKNIX/packages/linux-firmware/kernel-firmware/extra-firmware/panels).
- Note: A 64 GB image is only available from Anbernic customer service. MinUI does not list this model. Knulli warns that its 20250813 release does not boot on newer hardware revisions.

<a id="anbernic-rg35xx-sp"></a>
### Anbernic RG35XX SP

`anbernic-rg35xx-sp`, Allwinner H700

- Linux: [1.1.5](https://anbernic.com/pages/system-update): full package, 2.3 GB, 2026-05-22, from the maker, link opens. Date taken from the package name; 16 GB card image without games. This card image may include games: only the page that links it is named.
- Chip firmware for a Linux build: ROCKNIX boots the H700 without vendor blobs (U-Boot v2026.01 and Trusted Firmware-A 2.12.0, both built from source); the Wi-Fi/Bluetooth chip RTL8821CS uses rtw88/rtw8821c_fw.bin, rtl_bt/rtl8821cs_fw.bin and rtl_bt/rtl8821cs_config.bin from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309); the screen set-up files panels/anbernic,*.panel are in the ROCKNIX repository (https://github.com/ROCKNIX/distribution, projects/ROCKNIX/packages/linux-firmware/kernel-firmware/extra-firmware/panels).
- Note: A 64 GB image is only available from Anbernic customer service. Screen revisions exist (original and v2 panel). Knulli warns that its 20250813 release does not boot on newer hardware revisions.

<a id="anbernic-rg40xx-h"></a>
### Anbernic RG40XX H

`anbernic-rg40xx-h`, Allwinner H700

- Linux: [1.1.0](https://anbernic.com/pages/system-update): full package, 2.3 GB, 2026-05-21, from the maker, link opens. Date taken from the package name; 16 GB card image without games. This card image may include games: only the page that links it is named.
- Chip firmware for a Linux build: ROCKNIX boots the H700 without vendor blobs (U-Boot v2026.01 and Trusted Firmware-A 2.12.0, both built from source); the Wi-Fi/Bluetooth chip RTL8821CS uses rtw88/rtw8821c_fw.bin, rtl_bt/rtl8821cs_fw.bin and rtl_bt/rtl8821cs_config.bin from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309); the screen set-up files panels/anbernic,*.panel are in the ROCKNIX repository (https://github.com/ROCKNIX/distribution, projects/ROCKNIX/packages/linux-firmware/kernel-firmware/extra-firmware/panels).
- Note: A 64 GB image is only available from Anbernic customer service. Screen revisions exist (original and v2 panel).

<a id="anbernic-rg40xx-v"></a>
### Anbernic RG40XX V

`anbernic-rg40xx-v`, Allwinner H700

- Linux: [1.1.1](https://anbernic.com/pages/system-update): full package, 2.3 GB, 2026-05-21, from the maker, link opens. Date taken from the package name; 16 GB card image without games. This card image may include games: only the page that links it is named.
- Chip firmware for a Linux build: ROCKNIX boots the H700 without vendor blobs (U-Boot v2026.01 and Trusted Firmware-A 2.12.0, both built from source); the Wi-Fi/Bluetooth chip RTL8821CS uses rtw88/rtw8821c_fw.bin, rtl_bt/rtl8821cs_fw.bin and rtl_bt/rtl8821cs_config.bin from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309); the screen set-up files panels/anbernic,*.panel are in the ROCKNIX repository (https://github.com/ROCKNIX/distribution, projects/ROCKNIX/packages/linux-firmware/kernel-firmware/extra-firmware/panels).
- Note: A 64 GB image is only available from Anbernic customer service. The page says V1.1.1, the file name says V1.1.1.0. Screen revisions exist (original and v2 panel).

<a id="anbernic-rg280h"></a>
### Anbernic RG280H

`anbernic-rg280h`, Ingenic JZ4770 (inferred)

- No original firmware found.
- Note: No original firmware found (searched: Anbernic's update page, DroiX, web search). Adam image names the RG280 family without listing the H version. Chip inferred from that family, not checked for this model.

<a id="anbernic-rg280m"></a>
### Anbernic RG280M

`anbernic-rg280m`, Ingenic JZ4770

- Linux: [version not stated](https://mega.nz/folder/4qMyTA5Y#HXijMss4SwZqg2bAIILzdw): full package, 985 MB, 2024-02-21 (file date), from the maker, link not checked. [Page](https://anbernic.com/pages/system-update). RG280V-EN16GB.rar in a folder named RG280V-M-EN16GB; no version number; date is the upload date.
- Note: The maker offers one package for RG280V and RG280M, without a version number.

<a id="anbernic-rg280v"></a>
### Anbernic RG280V

`anbernic-rg280v`, Ingenic JZ4770

- Linux: [version not stated](https://mega.nz/folder/4qMyTA5Y#HXijMss4SwZqg2bAIILzdw): full package, 985 MB, 2024-02-21 (file date), from the maker, link not checked. [Page](https://anbernic.com/pages/system-update). RG280V-EN16GB.rar in a folder named RG280V-M-EN16GB; no version number; date is the upload date.
- Note: The maker offers one package for RG280V and RG280M, without a version number.

<a id="anbernic-rg300"></a>
### Anbernic RG300

`anbernic-rg300`, Ingenic JZ4760B

- No original firmware found.
- Note: No original firmware found (searched: Anbernic's update page, DroiX, web search); a search result says the maker's Chinese site has an RG300 entry, which was not opened. Several screen versions exist (bright, dim, IPS) and each needs its own RetroFW file.

<a id="anbernic-rg300x"></a>
### Anbernic RG300X

`anbernic-rg300x`, Ingenic JZ4770

- Linux: [210720](https://anbernic.com/pages/system-update): full package, 3.1 GB, 2021-07-20, from the maker, link opens. RG300X-16GB-EN210720.rar with HDMI support; date taken from the file name. Not shown to be free of games or personal data: only the listing page is linked.
- Note: muOS marks its build for this model as an early release.

<a id="anbernic-rg350"></a>
### Anbernic RG350

`anbernic-rg350`, Ingenic JZ4770

- Linux: [version not stated](https://mega.nz/folder/pik0EBiA#0u6LBbqoA_vyAfNszNAS7w): full package, 1.21 GB, 2024-02-21 (file date), from the maker, link not checked. [Page](https://anbernic.com/pages/system-update). RG350-EN16GB.rar without a version number; date is the upload date.
- Note: The firmware has no version number. A web search result also names an older maker's package RG350/RG350P-0521.

<a id="anbernic-rg350m"></a>
### Anbernic RG350M

`anbernic-rg350m`, Ingenic JZ4770

- Linux: [version not stated](https://we.tl/t-PYWjH1Ted2): full package, 3.97 GB, 2024-06-08 (file date), from the maker, link not checked. [Page](https://anbernic.com/pages/system-update). Offered by the maker as RG350P/M system image, but the only image inside is named 350P.img; no version number; date is the upload date.
- Linux: [version not stated](https://droix.net/knowledge-base/kb-dl/anbernic-rg350m-stock-os-image/Unversioned/): full package, 2023-06-07 (file date), third party, link not checked. [Page](https://droix.net/knowledge-base/device/rg350m/). Stock image for this model offered by the shop DroiX; date is that of the listing.
- Note: The RG350M has its own screen, so check that the maker's shared image fits before use. A web search result names a maker's package RG350M-0706 that was not opened.

<a id="anbernic-rg350p"></a>
### Anbernic RG350P

`anbernic-rg350p`, Ingenic JZ4770

- Linux: [version not stated](https://we.tl/t-PYWjH1Ted2): full package, 3.97 GB, 2024-06-08 (file date), from the maker, link not checked. [Page](https://anbernic.com/pages/system-update). 350P.img plus a kernel file, no version number; date is the WeTransfer upload date in the link.
- Note: The firmware has no version number.

<a id="anbernic-rg351m"></a>
### Anbernic RG351M

`anbernic-rg351m`, Rockchip RK3326

- Linux: [3.8.2](https://anbernic.com/pages/system-update): full package, 739 MB, 2023-10-14, from the maker, link opens. One image for RG351P and RG351M, 4 GB card, no games. This card image may include games: only the page that links it is named.
- Chip firmware for a Linux build: ROCKNIX pins https://github.com/rockchip-linux/rkbin at commit 3e288fe814e059dd06833495f845cab04ac20a5c and takes bin/rk33/rk3326_ddr_333MHz_v2.12.bin, bin/rk33/rk3326_miniloader_v1.40.bin and bin/rk33/rk3326_bl31_v1.37.elf from it; the optional closed graphics driver comes from https://github.com/ROCKNIX/libmali; general Wi-Fi files come from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309).
- Note: Metal version of the RG351P; AmberELEC uses the RG351P image. ArkOS for this model ended with a final image. Batocera's build is still version 42.

<a id="anbernic-rg351mp"></a>
### Anbernic RG351MP

`anbernic-rg351mp`, Rockchip RK3326

- Linux: [version not stated](https://droix.net/knowledge-base/kb-dl/anbernic-rg351mp-stock-os-image/Unversioned/): full package, 2023-06-07 (file date), third party, link not checked. [Page](https://droix.net/knowledge-base/device/rg351mp/). Stock image offered by the shop DroiX without a version; date is that of the listing, so the image may be older.
- Linux: 3.8 (inferred): full package, 2021-12-19, from the maker. [Page](https://win.anbernic.com/download/316.html). Known only from a web search result that names RG351MP-3.8EN-4GB-211219; the maker's page was not opened.
- Chip firmware for a Linux build: ROCKNIX pins https://github.com/rockchip-linux/rkbin at commit 3e288fe814e059dd06833495f845cab04ac20a5c and takes bin/rk33/rk3326_ddr_333MHz_v2.12.bin, bin/rk33/rk3326_miniloader_v1.40.bin and bin/rk33/rk3326_bl31_v1.37.elf from it; the optional closed graphics driver comes from https://github.com/ROCKNIX/libmali; general Wi-Fi files come from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309).
- Note: Not on Anbernic's current update page. Which of the two packages is newer is not known. ROCKNIX names only RG351 P, M and V. Units with the v2 screen need AmberELEC's pre-release image.

<a id="anbernic-rg351p"></a>
### Anbernic RG351P

`anbernic-rg351p`, Rockchip RK3326

- Linux: [3.8.2](https://anbernic.com/pages/system-update): full package, 739 MB, 2023-10-14, from the maker, link opens. One image for RG351P and RG351M, 4 GB card, no games. This card image may include games: only the page that links it is named.
- Chip firmware for a Linux build: ROCKNIX pins https://github.com/rockchip-linux/rkbin at commit 3e288fe814e059dd06833495f845cab04ac20a5c and takes bin/rk33/rk3326_ddr_333MHz_v2.12.bin, bin/rk33/rk3326_miniloader_v1.40.bin and bin/rk33/rk3326_bl31_v1.37.elf from it; the optional closed graphics driver comes from https://github.com/ROCKNIX/libmali; general Wi-Fi files come from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309).
- Note: ArkOS for this model ended with a final image. Batocera's build is still version 42.

<a id="anbernic-rg351v"></a>
### Anbernic RG351V

`anbernic-rg351v`, Rockchip RK3326

- Linux: [3.8.2](https://drive.google.com/drive/folders/1p_a635SBafhq08jCU7JFS9JZ3jSTW0xy): full package, 1.7 GB, 2023-03-04, from the maker, link opens. [Page](https://anbernic.com/pages/system-update). Image for a 4 GB card.
- Chip firmware for a Linux build: ROCKNIX pins https://github.com/rockchip-linux/rkbin at commit 3e288fe814e059dd06833495f845cab04ac20a5c and takes bin/rk33/rk3326_ddr_333MHz_v2.12.bin, bin/rk33/rk3326_miniloader_v1.40.bin and bin/rk33/rk3326_bl31_v1.37.elf from it; the optional closed graphics driver comes from https://github.com/ROCKNIX/libmali; general Wi-Fi files come from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309).
- Note: Units with the v2 screen need AmberELEC's pre-release image; Batocera lists only the v1 screen and is still at version 42.

<a id="anbernic-rg353m"></a>
### Anbernic RG353M

`anbernic-rg353m`, Rockchip RK3566

- Android: [1.20](https://drive.google.com/file/d/1EH5bzLU1qnMRoVGyhQTGxCUbCOfbyINN/view): full package, 1.1 GB, from the maker, link opens. [Page](https://anbernic.com/pages/system-update). Android 11, one package for RG353M, P and V; no date shown.
- Linux: [20230403](https://drive.google.com/drive/folders/1qVCN_xsQGrvtZzhClBltbslQ86f8Yrji): full package, 2.3 GB, 2023-04-03, from the maker, link opens. [Page](https://anbernic.com/pages/system-update). One 64-bit image for RG353P, PS, M, V and VS.
- Chip firmware for a Linux build: ROCKNIX pins https://github.com/rockchip-linux/rkbin at commit 3e288fe814e059dd06833495f845cab04ac20a5c and takes bin/rk35/rk3568_ddr_1560MHz_v1.26.bin (memory start-up) from it; BL31 is built from Trusted Firmware-A source; the Wi-Fi/Bluetooth chip RTL8821CS uses rtw88/rtw8821c_fw.bin and rtl_bt/rtl8821cs_*.bin from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309); the optional closed graphics driver comes from https://github.com/ROCKNIX/libmali.
- Note: Has Android and Linux. ROCKNIX does not support units whose internal storage still holds the old bootloader. GammaOS (RK3566) is no longer maintained; its author points to GammaOS Core.

<a id="anbernic-rg353p"></a>
### Anbernic RG353P

`anbernic-rg353p`, Rockchip RK3566

- Android: [1.20](https://drive.google.com/file/d/1EH5bzLU1qnMRoVGyhQTGxCUbCOfbyINN/view): full package, 1.1 GB, from the maker, link opens. [Page](https://anbernic.com/pages/system-update). Android 11, one package for RG353M, P and V; no date shown.
- Linux: [20230403](https://drive.google.com/drive/folders/1qVCN_xsQGrvtZzhClBltbslQ86f8Yrji): full package, 2.3 GB, 2023-04-03, from the maker, link opens. [Page](https://anbernic.com/pages/system-update). One 64-bit image for RG353P, PS, M, V and VS.
- Chip firmware for a Linux build: ROCKNIX pins https://github.com/rockchip-linux/rkbin at commit 3e288fe814e059dd06833495f845cab04ac20a5c and takes bin/rk35/rk3568_ddr_1560MHz_v1.26.bin (memory start-up) from it; BL31 is built from Trusted Firmware-A source; the Wi-Fi/Bluetooth chip RTL8821CS uses rtw88/rtw8821c_fw.bin and rtl_bt/rtl8821cs_*.bin from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309); the optional closed graphics driver comes from https://github.com/ROCKNIX/libmali.
- Note: Has Android and Linux. ROCKNIX does not support units whose internal storage still holds the old bootloader. GammaOS (RK3566) is no longer maintained; its author points to GammaOS Core.

<a id="anbernic-rg353ps"></a>
### Anbernic RG353PS

`anbernic-rg353ps`, Rockchip RK3566

- Linux: [20230403](https://drive.google.com/drive/folders/1qVCN_xsQGrvtZzhClBltbslQ86f8Yrji): full package, 2.3 GB, 2023-04-03, from the maker, link opens. [Page](https://anbernic.com/pages/system-update). One 64-bit image for RG353P, PS, M, V and VS.
- Chip firmware for a Linux build: ROCKNIX pins https://github.com/rockchip-linux/rkbin at commit 3e288fe814e059dd06833495f845cab04ac20a5c and takes bin/rk35/rk3568_ddr_1560MHz_v1.26.bin (memory start-up) from it; BL31 is built from Trusted Firmware-A source; the Wi-Fi/Bluetooth chip RTL8821CS uses rtw88/rtw8821c_fw.bin and rtl_bt/rtl8821cs_*.bin from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309); the optional closed graphics driver comes from https://github.com/ROCKNIX/libmali.
- Note: The maker offers only Linux for this model; Android comes from GammaOS Core. ROCKNIX's page title names P/M/V/VS, but its hardware table also names the PS.

<a id="anbernic-rg353v"></a>
### Anbernic RG353V

`anbernic-rg353v`, Rockchip RK3566

- Android: [1.20](https://drive.google.com/file/d/1EH5bzLU1qnMRoVGyhQTGxCUbCOfbyINN/view): full package, 1.1 GB, from the maker, link opens. [Page](https://anbernic.com/pages/system-update). Android 11, one package for RG353M, P and V; no date shown.
- Linux: [20230403](https://drive.google.com/drive/folders/1qVCN_xsQGrvtZzhClBltbslQ86f8Yrji): full package, 2.3 GB, 2023-04-03, from the maker, link opens. [Page](https://anbernic.com/pages/system-update). One 64-bit image for RG353P, PS, M, V and VS.
- Chip firmware for a Linux build: ROCKNIX pins https://github.com/rockchip-linux/rkbin at commit 3e288fe814e059dd06833495f845cab04ac20a5c and takes bin/rk35/rk3568_ddr_1560MHz_v1.26.bin (memory start-up) from it; BL31 is built from Trusted Firmware-A source; the Wi-Fi/Bluetooth chip RTL8821CS uses rtw88/rtw8821c_fw.bin and rtl_bt/rtl8821cs_*.bin from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309); the optional closed graphics driver comes from https://github.com/ROCKNIX/libmali.
- Note: Has Android and Linux; two screen revisions exist. ROCKNIX does not support units whose internal storage still holds the old bootloader. GammaOS (RK3566) is no longer maintained; its author points to GammaOS Core.

<a id="anbernic-rg353vs"></a>
### Anbernic RG353VS

`anbernic-rg353vs`, Rockchip RK3566

- Linux: [20230403](https://drive.google.com/drive/folders/1qVCN_xsQGrvtZzhClBltbslQ86f8Yrji): full package, 2.3 GB, 2023-04-03, from the maker, link opens. [Page](https://anbernic.com/pages/system-update). One 64-bit image for RG353P, PS, M, V and VS.
- Chip firmware for a Linux build: ROCKNIX pins https://github.com/rockchip-linux/rkbin at commit 3e288fe814e059dd06833495f845cab04ac20a5c and takes bin/rk35/rk3568_ddr_1560MHz_v1.26.bin (memory start-up) from it; BL31 is built from Trusted Firmware-A source; the Wi-Fi/Bluetooth chip RTL8821CS uses rtw88/rtw8821c_fw.bin and rtl_bt/rtl8821cs_*.bin from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309); the optional closed graphics driver comes from https://github.com/ROCKNIX/libmali.
- Note: The maker offers only Linux for this model; Android comes from GammaOS Core. ArkOS uses one image for RG353V and VS; dArkOS names only the V.

<a id="anbernic-rg405m"></a>
### Anbernic RG405M

`anbernic-rg405m`, Unisoc T618

- Android: 1.18 (inferred): only over the air or announced, no file found, from the maker. [Page](https://anbernic.com/products/rg405m). Version as quoted by a web search from Anbernic's product page; no file found.
- Note: Not listed on Anbernic's update page; no original package found (searched the update page and the web).

<a id="anbernic-rg405v"></a>
### Anbernic RG405V

`anbernic-rg405v`, Unisoc T618

- Android: 1.23: only over the air or announced, no file found, third party. [Page](https://github.com/picaso1-cloud/rg405v-internals). An owner reports this version on their device; no file found.
- Note: Not listed on Anbernic's update page; no original package found (searched the update page and the web).

<a id="anbernic-rg406h"></a>
### Anbernic RG406H

`anbernic-rg406h`, Unisoc T820

- Android: [1.39](https://drive.google.com/drive/folders/1RsQiAd9NoqiagaoYNUi9SuEkqeMbKHBg): update from 1.38, 150 MB, 2026-07-06 (file date), from the maker, link opens. [Page](https://anbernic.com/pages/system-update).
- Android: [1.38](https://drive.google.com/drive/folders/1RsQiAd9NoqiagaoYNUi9SuEkqeMbKHBg): update from 1.37, 173 MB, 2025-08-07 (file date), from the maker, link opens. [Page](https://anbernic.com/pages/system-update).
- Android: [1.37](https://drive.google.com/file/d/18ss2VgR1o_05EQQvM-k0PtA9TrC7a3oQ): type not stated, 127 MB, 2025-06-04 (file date), from the maker, link opens. [Page](https://drive.google.com/drive/folders/1kV8fwe7mMY3VqoaHKf7L4-1qu0nzBBxB). Its size points to an update, not a full package (inferred).
- Android: [1.31](https://drive.google.com/file/d/1UVdcEFBBagm4Dmj28w8tyiQuGFyVhXAk): full package, 3.0 GB, third party, link opens. [Page](https://github.com/TheGammaSqueeze/Bootloader_Unlock_Anbernic_T820). Linked by TheGammaSqueeze, not by the maker; who made it is not proven.

<a id="anbernic-rg406v"></a>
### Anbernic RG406V

`anbernic-rg406v`, Unisoc T820

- Android: [1.30](https://drive.google.com/drive/folders/1Q7yNeVRJXeCoy2_bTgJazDbpVlqVMCR7): update from 1.29, 140 MB, 2026-07-06 (file date), from the maker, link opens. [Page](https://anbernic.com/pages/system-update).
- Android: [1.29](https://drive.google.com/drive/folders/1Q7yNeVRJXeCoy2_bTgJazDbpVlqVMCR7): update from 1.28, 174 MB, 2025-08-07 (file date), from the maker, link opens. [Page](https://anbernic.com/pages/system-update).
- Android: [1.28](https://drive.google.com/file/d/14dphA23QHuMyODCCBqsf69aqY3LOyeFj): type not stated, 127 MB, 2025-06-04 (file date), from the maker, link opens. [Page](https://drive.google.com/drive/folders/1kV8fwe7mMY3VqoaHKf7L4-1qu0nzBBxB). Its size points to an update, not a full package (inferred).
- Android: [1.26](https://we.tl/t-1OpOsLwr2b): type not stated, from the maker, link **dead**. [Page](https://anbernic.com/pages/system-update). The WeTransfer page answers, but whether the file is still there was not checked.
- Android: [1.24](https://drive.google.com/file/d/10ivdlP5CsVInWOa66RpjjCxLI38Lo1-2): full package, 3.5 GB, third party, link opens. [Page](https://github.com/TheGammaSqueeze/Bootloader_Unlock_Anbernic_T820). Linked by TheGammaSqueeze, not by the maker; who made it is not proven.

<a id="anbernic-rg476h"></a>
### Anbernic RG476H

`anbernic-rg476h`, Unisoc T820

- Android: [1.53](https://drive.google.com/drive/folders/1aZich4oO4wF96t8fWVHS10fog3YFaYY9): update from 1.52, 67 MB, 2026-07-03 (file date), from the maker, link opens. [Page](https://anbernic.com/pages/system-update).
- Android: [1.52](https://drive.google.com/file/d/1IKqne9SkjVwHpeS-LMyrDfELTW7vb4N_): full package, 3.0 GB, third party, link opens. [Page](https://github.com/TheGammaSqueeze/Bootloader_Unlock_Anbernic_T820). Linked by TheGammaSqueeze, not by the maker; who made it is not proven.
- Note: The full package is exactly the version the newest update starts from.

<a id="anbernic-rg477m"></a>
### Anbernic RG477M

`anbernic-rg477m`, MediaTek Dimensity 8300

- Android: [1.32](https://we.tl/t-pn982LPWbqH2s6hO): update from 1.30, 2026-05-29 (file date), from the maker, link not checked. [Page](https://anbernic.com/pages/system-update). The WeTransfer page answers, but whether the file is still there was not checked.
- Android: [1.30](https://github.com/TheGammaSqueeze/Anbernic_RG477M_Unbricker/releases): full package, 4.0 GB, 2025-12-27, third party, link opens. [Page](https://github.com/TheGammaSqueeze/Anbernic_RG477M_Unbricker). Repair package by TheGammaSqueeze for SP Flash Tool; not from the maker, contents not opened.
- Note: Full package 1.30 is the version the newest update starts from.

<a id="anbernic-rg477v"></a>
### Anbernic RG477V

`anbernic-rg477v`, MediaTek Dimensity 8300

- Android: [1.39](https://we.tl/t-Mmn9KX7oK8cjNrB4): update from 1.38, 2026-05-29 (file date), from the maker, link not checked. [Page](https://anbernic.com/pages/system-update). The WeTransfer page answers, but whether the file is still there was not checked.
- Android: [1.34](https://github.com/TheGammaSqueeze/Anbernic_RG477V_Unbricker/releases): full package, 3.9 GB, 2025-12-22, third party, link opens. [Page](https://github.com/TheGammaSqueeze/Anbernic_RG477V_Unbricker). Repair package by TheGammaSqueeze for SP Flash Tool; not from the maker, contents not opened.
- Note: The step from 1.34 to 1.38 was not found.

<a id="anbernic-rg503"></a>
### Anbernic RG503

`anbernic-rg503`, Rockchip RK3566

- Linux: [20221102](https://drive.google.com/drive/folders/1YC-sQ43j3Y55vP8H_mQz3RrWOwHtmw_H): full package, 2.3 GB, 2022-11-02, from the maker, link opens. [Page](https://anbernic.com/pages/system-update). 64-bit system B, English.
- Chip firmware for a Linux build: ROCKNIX pins https://github.com/rockchip-linux/rkbin at commit 3e288fe814e059dd06833495f845cab04ac20a5c and takes bin/rk35/rk3568_ddr_1560MHz_v1.26.bin (memory start-up) from it; BL31 is built from Trusted Firmware-A source; the Wi-Fi/Bluetooth chip RTL8821CS uses rtw88/rtw8821c_fw.bin and rtl_bt/rtl8821cs_*.bin from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309); the optional closed graphics driver comes from https://github.com/ROCKNIX/libmali.
- Note: The maker offers only Linux; Android comes from GammaOS Core.

<a id="anbernic-rg505"></a>
### Anbernic RG505

`anbernic-rg505`, Unisoc T618

- Android: [1.22](https://drive.google.com/file/d/1D43MvuMAaji2mHYk-vb3H8UwkcCB9Vgs): update only, 94 MB, from the maker, link opens. [Page](https://anbernic.com/pages/system-update). File name: 'RG505.update to V1.22.zip'; the version it starts from is not stated.
- Note: No full package found.

<a id="anbernic-rg552"></a>
### Anbernic RG552

`anbernic-rg552`, Rockchip RK3399

- Android: [11](https://go.droix.co.uk/RG552-ANDROID-11): type not stated, 2022-04-08, third party, link refused our check. [Page](https://droix.net/blogs/en-au/rg552-firmware-update-how-to-update-android-linux-os-firmware/). Android 11, linked by the shop DroiX; whether it comes from the maker is not stated.
- Android: [1.11e](https://droix.net/knowledge-base/kb-dl/anbernic-rg552-stock-os-images/Android%20v1.11e/): full package, 2021-12-14, third party, link not checked. [Page](https://droix.net/blogs/en-au/rg552-firmware-update-how-to-update-android-linux-os-firmware/). RG552-Android-v1.11e.zip, offered by DroiX.
- Linux: [20211209](https://drive.google.com/file/d/1am77YLSSbsF4nPVG5LOUGtjNbn1FgeML/view): full package, 1.5 GB, 2021-12-09, from the maker, link opens. [Page](https://anbernic.com/pages/system-update). RG552-EN-20211209.zip.
- Chip firmware for a Linux build: ROCKNIX pins https://github.com/rockchip-linux/rkbin at commit 3e288fe814e059dd06833495f845cab04ac20a5c and takes bin/rk33/rk3399_ddr_933MHz_v1.30.bin and bin/rk33/rk3399_miniloader_v1.30.bin from it; BL31 is built from Trusted Firmware-A source; ROCKNIX adds rtlwifi/rtl8188fufw.bin from https://github.com/kelebek333/rtl8188fu (the file is also in linux-firmware.git).
- Note: Anbernic's page links only the Linux system. Batocera's build is still version 39.

<a id="anbernic-rg556"></a>
### Anbernic RG556

`anbernic-rg556`, Unisoc T820

- Android: [1.16](https://drive.google.com/drive/folders/1ZoalMCCm5k-JSxGYKA3lYQATtyfmPJVL): update from 1.15, 147 MB, 2026-07-06 (file date), from the maker, link opens. [Page](https://anbernic.com/pages/system-update).
- Android: [1.15](https://drive.google.com/drive/folders/1ZoalMCCm5k-JSxGYKA3lYQATtyfmPJVL): update from 1.14, 161 MB, 2025-08-07 (file date), from the maker, link opens. [Page](https://anbernic.com/pages/system-update).
- Android: [1.14](https://drive.google.com/file/d/1Wd1I_97O97WYAYitYfvLkJoU73xZW3iH): type not stated, 137 MB, 2025-06-04 (file date), from the maker, link opens. [Page](https://drive.google.com/drive/folders/1kV8fwe7mMY3VqoaHKf7L4-1qu0nzBBxB). Its size points to an update, not a full package (inferred).
- Android: [1.12](https://we.tl/t-XI5vwOwqfK): type not stated, from the maker, link **dead**. [Page](https://anbernic.com/pages/system-update). The WeTransfer page answers, but whether the file is still there was not checked.
- Android: [1.11](https://drive.google.com/file/d/1hYuUPBTHAghZXXVt5urnAhJP-_vofg3K): full package, 3.4 GB, third party, link opens. [Page](https://github.com/TheGammaSqueeze/Bootloader_Unlock_Anbernic_T820). Linked by TheGammaSqueeze, not by the maker; who made it is not proven.

<a id="anbernic-rg557"></a>
### Anbernic RG557

`anbernic-rg557`, MediaTek Dimensity 8300

- Android: [1.28](https://drive.google.com/drive/folders/1WnpXiN01LbPYSNTo13fMoAetV8saBH0Z): update from 1.25, 70 MB, 2026-06-09 (file date), from the maker, link opens. [Page](https://anbernic.com/pages/system-update). Separate files update from 1.25, 1.26 and 1.27.
- Android: [1.26](https://github.com/TheGammaSqueeze/Anbernic_RG557_Unbricker/releases): full package, 3.7 GB, 2026-03-26, third party, link opens. [Page](https://github.com/TheGammaSqueeze/Anbernic_RG557_Unbricker). Repair package by TheGammaSqueeze for SP Flash Tool; not from the maker, contents not opened.
- Android: [1.25](https://github.com/TheGammaSqueeze/Anbernic_RG557_Unbricker/releases): full package, 4.2 GB, 2026-01-02, third party, link opens. [Page](https://github.com/TheGammaSqueeze/Anbernic_RG557_Unbricker). Repair package by TheGammaSqueeze for SP Flash Tool; not from the maker, contents not opened.
- Note: Full package 1.26 plus the update from 1.26 gives 1.28.

<a id="anbernic-rg-35"></a>
### Anbernic RG 35

`anbernic-rg-35`, Rockchip RK3326

- Linux: [1.0.0](https://anbernic.com/pages/system-update): full package, 1.84 GB, 2026-09-02 (file date), from the maker, link not checked. File anbernicos-aarch64-v1.0.0.img.gz, system without games; date is the WeTransfer upload date in the link. This card image may include games: only the page that links it is named.
- Chip firmware for a Linux build: ROCKNIX pins https://github.com/rockchip-linux/rkbin at commit 3e288fe814e059dd06833495f845cab04ac20a5c and takes bin/rk33/rk3326_ddr_333MHz_v2.12.bin, bin/rk33/rk3326_miniloader_v1.40.bin and bin/rk33/rk3326_bl31_v1.37.elf from it; the optional closed graphics driver comes from https://github.com/ROCKNIX/libmali; general Wi-Fi files come from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309).
- Note: Not the RG35XX: a separate model from September 2026. Chip read in two reviews. A 32 GB image with games is only available from customer service. AmberELEC added this model to its RG351MP image in September 2026 (pull request 1054); its last stable release is older, so use the pre-release. No ROCKNIX device file found.

<a id="anbernic-rg-47g1"></a>
### Anbernic RG 47G1

`anbernic-rg-47g1`, Qualcomm Snapdragon G1 Gen 2

- No original firmware found.
- Note: New in December 2026. No original firmware and no custom firmware found (searched Anbernic's update page and the web).

<a id="anbernic-rg-55g1"></a>
### Anbernic RG 55G1

`anbernic-rg-55g1`, Qualcomm Snapdragon G1 Gen 2

- No original firmware found.
- Note: No original firmware found (searched Anbernic's update page and the web).

<a id="anbernic-rg-arc-d"></a>
### Anbernic RG ARC-D

`anbernic-rg-arc-d`, Rockchip RK3566

- Linux: [V12](https://we.tl/t-aLk1XNWImd): full package, 2.42 GB, 2024-01-20, from the maker, link not checked. [Page](https://anbernic.com/pages/system-update). File anbernicos-v12-20240120.img.gz; the maker's page writes 20240104-V12.
- Android: [version not stated](https://drive.google.com/drive/folders/1jCLkn8B6eU3BmsLne9vEdIC-yyRkBTZ7): full package, 3.6 GB, 2023-11-10 (file date), from the maker, link opens. [Page](https://anbernic.com/pages/system-update). update.img without a version number; the folder is named ARC-D-Android OS.
- Chip firmware for a Linux build: ROCKNIX pins https://github.com/rockchip-linux/rkbin at commit 3e288fe814e059dd06833495f845cab04ac20a5c and takes bin/rk35/rk3568_ddr_1560MHz_v1.26.bin (memory start-up) from it; BL31 is built from Trusted Firmware-A source; the Wi-Fi/Bluetooth chip RTL8821CS uses rtw88/rtw8821c_fw.bin and rtl_bt/rtl8821cs_*.bin from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309); the optional closed graphics driver comes from https://github.com/ROCKNIX/libmali.
- Note: Has Android and Linux. The Linux date differs: 20240104 on the page, 20240120 in the file name. ROCKNIX does not support units whose internal storage still holds the old bootloader. GammaOS (RK3566) is no longer maintained; its author points to GammaOS Core.

<a id="anbernic-rg-arc-s"></a>
### Anbernic RG ARC-S

`anbernic-rg-arc-s`, Rockchip RK3566

- Linux: [V12](https://we.tl/t-aLk1XNWImd): full package, 2.42 GB, 2024-01-20, from the maker, link not checked. [Page](https://anbernic.com/pages/system-update). File anbernicos-v12-20240120.img.gz; the maker's page writes 20240104-V12.
- Chip firmware for a Linux build: ROCKNIX pins https://github.com/rockchip-linux/rkbin at commit 3e288fe814e059dd06833495f845cab04ac20a5c and takes bin/rk35/rk3568_ddr_1560MHz_v1.26.bin (memory start-up) from it; BL31 is built from Trusted Firmware-A source; the Wi-Fi/Bluetooth chip RTL8821CS uses rtw88/rtw8821c_fw.bin and rtl_bt/rtl8821cs_*.bin from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309); the optional closed graphics driver comes from https://github.com/ROCKNIX/libmali.
- Note: The maker's Android package is for the ARC-D only (folder name); Android for this model comes from GammaOS Core. The Linux date differs: 20240104 on the page, 20240120 in the file name. Knulli lists the model but offers no package in its releases.

<a id="anbernic-rg-cube"></a>
### Anbernic RG Cube

`anbernic-rg-cube`, Unisoc T820

- Android: [1.16](https://drive.google.com/file/d/1ICDUJ5ZRYxZN1FQ2Ls87qX5cdkKM_HvE): update from 1.15, 177 MB, 2025-08-07 (file date), from the maker, link opens. [Page](https://drive.google.com/drive/folders/1yl70c8N38ooLlYn4xoe0CbNYjkmf5Ll8). In Anbernic's Drive folder 'T820 Series Upgrade', subfolder RGCube, V1.15_to_V1.16. Announced on 2025-08-14 as an over-the-air update. Downloaded and read: starts from build dell06032242 (V1.15) and gives dell08080110.
- Android: [1.15](https://drive.google.com/file/d/13VF9fH9FDNTVokAzw8W2_R_taB0H58kT): update from 1.13, 132 MB, 2025-06-04 (file date), from the maker, link opens. [Page](https://drive.google.com/drive/folders/1kV8fwe7mMY3VqoaHKf7L4-1qu0nzBBxB). In Anbernic's Drive folder 'T820 Series Upgrade', which the update page links under RG 406H V1.37. Downloaded and read: starts from build dell02282307 (V1.13).
- Android: [1.13](https://we.tl/t-Pec9Dlijtv): type not stated, from the maker, link **dead**. [Page](https://anbernic.com/pages/system-update). WeTransfer: the transfer no longer exists.
- Android: [1.10](https://github.com/TheGammaSqueeze/Bootloader_Unlock_Anbernic_T820): full package, 3.4 GB, third party, link opens. Linked by TheGammaSqueeze, not by the maker; who made it is not proven. Its contents show it was read out of a used device (serial number and running logs inside). The file was read out of a used device and holds its serial number and logs, so only the page that links it is named.
- Note: No full package newer than 1.10 and no update from 1.10 to 1.13 was found. The bootloader, modem and security parts inside GammaOS Next 1.2 are byte for byte Anbernic's V1.13, checked against the checksums in Anbernic's own V1.15 update.

<a id="anbernic-rg-cubexx"></a>
### Anbernic RG CubeXX

`anbernic-rg-cubexx`, Allwinner H700

- Linux: [1.0.7](https://anbernic.com/pages/system-update): full package, 2.3 GB, 2026-05-25, from the maker, link opens. Date taken from the package name; 16 GB card image without games. This card image may include games: only the page that links it is named.
- Chip firmware for a Linux build: ROCKNIX boots the H700 without vendor blobs (U-Boot v2026.01 and Trusted Firmware-A 2.12.0, both built from source); the Wi-Fi/Bluetooth chip RTL8821CS uses rtw88/rtw8821c_fw.bin, rtl_bt/rtl8821cs_fw.bin and rtl_bt/rtl8821cs_config.bin from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309); the screen set-up files panels/anbernic,*.panel are in the ROCKNIX repository (https://github.com/ROCKNIX/distribution, projects/ROCKNIX/packages/linux-firmware/kernel-firmware/extra-firmware/panels).
- Note: A 64 GB image is only available from Anbernic customer service. Batocera has separate builds for LPDDR3 and LPDDR4 units. Knulli warns that its 20250813 release does not boot on newer hardware revisions.

<a id="anbernic-rg-dds"></a>
### Anbernic RG DDS

`anbernic-rg-dds`, Qualcomm Snapdragon G2 Gen 2

- Android: 1.6.27 (inferred): only over the air or announced, no file found, 599 MB, 2026-12-18, from the maker. [Page](https://anbernic.com/blogs/news/rg-dds-v1-6-27-system-update). Version, date and size as quoted by a web search from Anbernic's announcement and news sites; delivered over the air, no file found.
- Note: LineageOS opened repositories for it on 2026-12-22; it is not in the official build list yet. GammaOS has a vendor tree based on factory package V1.5.24, no release seen.

<a id="anbernic-rg-ds"></a>
### Anbernic RG DS

`anbernic-rg-ds`, Rockchip RK3568

- Android: [1.18](https://we.tl/t-sstPjQA1Ptgo5edO): type not stated, 2026-05-21 (file date), from the maker, link not checked. [Page](https://anbernic.com/pages/system-update). The WeTransfer page answers, but whether the file is still there was not checked.
- Android: [1.15](https://drive.google.com/drive/folders/1DaRLa3v98xs3KeBsLeYeLH8mTVNL3twt): full package, 5.0 GB, 2025-12-08 (file date), from the maker, link opens. [Page](https://anbernic.com/pages/system-update). update.img for the Rockchip SD card tool.
- Linux: [Linux 1.1](https://drive.google.com/drive/folders/13bdmmtoWmKKhLcS5mec9pdPwrszaQBvh): full package, 1.7 GB, 2026-10-09 (file date), from the maker, link opens. [Page](https://anbernic.com/pages/system-update). SD card image, plus a 47 MB add-on dated 2026-10-22.
- Linux: [Linux 1.0](https://drive.google.com/drive/folders/12bvOLv3b6-rX8LE1QNLThqImv8U_1_AY): full package, 1.6 GB, 2026-05-14 (file date), from the maker, link opens. [Page](https://anbernic.com/pages/system-update).
- Chip firmware for a Linux build: Mali GPU firmware: arm/mali in linux-firmware.git; boot files: github.com/rockchip-linux/rkbin

<a id="anbernic-rg-ds-plus"></a>
### Anbernic RG DS Plus

`anbernic-rg-ds-plus`, Rockchip RK3568

- Linux: [Linux 1.2](https://drive.google.com/file/d/1uu7Mjh27o7Ar8ldetILNk7C8VhEQAJkh): full package, 1.2 GB, 2026-11-11 (file date), from the maker, link opens. [Page](https://drive.google.com/drive/folders/1ch6kJqzcLvhQVmefcDhgvGdYU_5mpOKe). File 'RGDSPLUS-V1.2-EN20261109.IMG.7z'; that it is the Linux system is inferred from its form.
- Linux: [1.0.2](https://drive.google.com/file/d/1SLohVk1_qsgemN2RyFyg26cgUUpwgln3): update only, 1.6 MB, from the maker, link opens. [Page](https://anbernic.com/pages/system-update). Small update file (nnddss-update-1-0-2.tar.xz).
- Chip firmware for a Linux build: Mali GPU firmware: arm/mali in linux-firmware.git; boot files: github.com/rockchip-linux/rkbin
- Note: No original Android package found.

<a id="anbernic-rg-nano"></a>
### Anbernic RG Nano

`anbernic-rg-nano`, Allwinner V3s

- Linux: [1.0.1](https://droix.net/knowledge-base/kb-dl/rg-nano-firmware/Unversioned/): update only, 2023-06-29 (file date), third party, link not checked. [Page](https://droix.net/knowledge-base/article/how-to-update-the-rg-nano-firmware/). Update file (.fwu) offered by the shop DroiX; date is that of the DroiX listing.
- Linux: [version not stated](https://droix.net/knowledge-base/kb-dl/anbernic-rg-nano-stock-os-image/Unversioned/): full package, 2023-06-07 (file date), third party, link not checked. [Page](https://droix.net/knowledge-base/device/rg-nano/). Full stock image offered by DroiX without a version; date is that of the listing.
- Note: Anbernic's update page describes a newest version but names no number and gives the link only through customer service. Chip not confirmed on a maker's page.

<a id="anbernic-rg-rotate"></a>
### Anbernic RG Rotate

`anbernic-rg-rotate`, Unisoc T618

- Android: [1.44](https://drive.google.com/drive/folders/1ycpwWTvehxPnAQ5VKle7MBrny9yS3fNC): update from 1.43, 24 MB, 2026-06-20 (file date), from the maker, link opens. [Page](https://anbernic.com/pages/system-update).
- Note: No full package found.

<a id="anbernic-rg-slide"></a>
### Anbernic RG Slide

`anbernic-rg-slide`, Unisoc T820

- Android: [1.50](https://drive.google.com/drive/folders/1gq_ZrIl_wP98dgVNIqRqqOFKswgJoW72): update from 1.49, 69 MB, 2026-07-03 (file date), from the maker, link opens. [Page](https://anbernic.com/pages/system-update).
- Android: [1.49](https://drive.google.com/drive/folders/1gq_ZrIl_wP98dgVNIqRqqOFKswgJoW72): update from 1.46, 127 MB, 2025-08-07 (file date), from the maker, link opens. [Page](https://anbernic.com/pages/system-update). A second file updates from 1.47 (126 MB).
- Android: [1.46](https://drive.google.com/file/d/1cyom-UX0uiVYRq8MovFcDb8nRYm_68nb): full package, 3.1 GB, third party, link opens. [Page](https://github.com/TheGammaSqueeze/Bootloader_Unlock_Anbernic_T820). Linked by TheGammaSqueeze, not by the maker; who made it is not proven.
- Note: The chain 1.46 (full), 1.49, 1.50 is complete.

<a id="anbernic-rg-sp"></a>
### Anbernic RG SP

`anbernic-rg-sp`, Allwinner H700

- Linux: [1.0.1](https://anbernic.com/pages/system-update): full package, 2.3 GB, 2026-06-24, from the maker, link opens. Date taken from the package name; 16 GB card image without games. This card image may include games: only the page that links it is named.
- Chip firmware for a Linux build: ROCKNIX boots the H700 without vendor blobs (U-Boot v2026.01 and Trusted Firmware-A 2.12.0, both built from source); the Wi-Fi/Bluetooth chip RTL8821CS uses rtw88/rtw8821c_fw.bin, rtl_bt/rtl8821cs_fw.bin and rtl_bt/rtl8821cs_config.bin from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git, ROCKNIX uses release 20260309); the screen set-up files panels/anbernic,*.panel are in the ROCKNIX repository (https://github.com/ROCKNIX/distribution, projects/ROCKNIX/packages/linux-firmware/kernel-firmware/extra-firmware/panels).
- Note: ROCKNIX's sources contain a device file for this model (sun50i-h700-anbernic-rg-sp.dts), but its device page does not list it. No Knulli package found.

<a id="anbernic-rg-vita"></a>
### Anbernic RG Vita

`anbernic-rg-vita`, Unisoc T618 (sources disagree)

- No original firmware found.
- Note: No original firmware found (searched Anbernic's update page and the web). GammaOS's notes say T820, its files are for the T618.

<a id="anbernic-rg-vita-pro"></a>
### Anbernic RG Vita Pro

`anbernic-rg-vita-pro`, Rockchip RK3576

- Android: [1.15](https://drive.google.com/drive/folders/11_q7ORVDi4dU9qAt5Z5VEuNQ62GtPL3j): update from 1.14, 161 MB, 2026-08-03 (file date), from the maker, link opens. [Page](https://anbernic.com/pages/system-update).
- Android: [1.14](https://we.tl/t-9obqxFfUuHgo8jyQ): type not stated, 2026-05-21 (file date), from the maker, link not checked. [Page](https://anbernic.com/pages/system-update). The WeTransfer page answers, but whether the file is still there was not checked.
- Linux: [Linux 1.0.1](https://drive.google.com/drive/folders/1T8UvUaV_BhT-MOrRKykgDDUvwd8Dkne-): full package, 2.3 GB, 2026-06-15 (file date), from the maker, link opens. [Page](https://anbernic.com/pages/system-update).
- Chip firmware for a Linux build: Mali GPU firmware: arm/mali in linux-firmware.git; boot files: github.com/rockchip-linux/rkbin

<a id="ayaneo-pocket-ace"></a>
### AYANEO Pocket ACE

`ayaneo-pocket-ace`, Qualcomm Snapdragon G3x Gen 2 (SM8550 family)

- Android: [20250430](https://drive.google.com/file/d/1A9fMI2brf9LlzVbW_14jY10fJflleiNX): full package, 3.8 GB, 2025-04-30 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). System package with flashing guide.
- Chip firmware for a Linux build: ROCKNIX extra-firmware, https://github.com/ROCKNIX/extra-firmware, folder SM8550/qcom/sm8550/ayaneo/ (audio and compute processors) and SM8550/ath12k (Wi-Fi); graphics files from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/sm8550/a740_zap.mbn. linux-firmware.git has no folder for this maker under qcom/sm8550/.

<a id="ayaneo-pocket-air"></a>
### AYANEO Pocket Air

`ayaneo-pocket-air`, MediaTek Dimensity 1200

- Android: [20231103](https://drive.google.com/file/d/1adbVj2SimNK_TFjA2ShnNrJ4wQOFJ_X2): full package, 6.8 GB, 2023-11-03 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). File name Pocket Air 20231103.7z; the page gives no version.
- Note: No custom firmware release found.

<a id="ayaneo-pocket-air-mini"></a>
### AYANEO Pocket Air Mini

`ayaneo-pocket-air-mini`, MediaTek Helio G90T

- Android: [20260716](https://drive.google.com/file/d/1d0a3DzwPvivaMnfEgmrCqJDvRMv3Mdxk): full package, 1.1 GB, 2026-07-16 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). BW02-20260716-260716_2032.zip, for SP Flash Tool. Flash guide on the same page.
- Note: Official packages of 2025 carried the name MP40AY2 instead of BW02. Whether the new package fits units with the older build is not stated on the page: compare the build number first.

<a id="ayaneo-pocket-dmg"></a>
### AYANEO Pocket DMG

`ayaneo-pocket-dmg`, Qualcomm Snapdragon G3x Gen 2 (SM8550 family)

- Android: [20250708](https://drive.google.com/file/d/1Ht__IwHiVz3kZRyQKgtcq3HgR9UaulXY): full package, 3.3 GB, 2025-07-08 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). AR02-7-8full-ota-update.zip, complete package for the local update.
- Android: [20241121](https://drive.google.com/file/d/1DNUvnw5svTRkIx8_nByaX-tjrL1gqNfx): full package, 2.4 GB, 2024-11-21 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). System package with flashing tool.
- Android: [20241115](https://drive.google.com/file/d/1xaiQIfy9xZ3_uzVxJmNlRHrzP9Ero3zJ): full package, 1.9 GB, 2024-11-15 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). Complete package for the local update.
- Chip firmware for a Linux build: ROCKNIX extra-firmware, https://github.com/ROCKNIX/extra-firmware, folder SM8550/qcom/sm8550/ayaneo/ (audio and compute processors) and SM8550/ath12k (Wi-Fi); graphics files from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/sm8550/a740_zap.mbn. linux-firmware.git has no folder for this maker under qcom/sm8550/.

<a id="ayaneo-pocket-ds"></a>
### AYANEO Pocket DS

`ayaneo-pocket-ds`, Qualcomm Snapdragon G3x Gen 2 (SM8550 family)

- Android: [20261104_140344](https://drive.google.com/file/d/1vt7G7Sv6k9IWRa8254ZMcYkxomITNRyP): full package, 3.3 GB, 2026-11-04 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). AR11_full_ota_user_20261104_140344.zip, complete package for the local update.
- Android: [20251104.124827](https://pan.baidu.com/s/18uOcYm4kUIEpzPNgW6I0yA?pwd=ij6a): full package, 2025-11-04 (file date), from the maker, link not checked. [Page](https://ayaneo.com.cn/support/download). Complete flashing package, newer than the one on the international page. Listed on the Chinese support page only, as a Baidu share (code is in the link); the content of the share was not checked.
- Android: [20251012.065902](https://drive.google.com/file/d/1edWYj7D0PJFcelg_Lu2eLtqKbiO8rljA): full package, 3.9 GB, 2025-10-12 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). For the Qualcomm rescue mode (QFIL); wipes the device.
- Chip firmware for a Linux build: ROCKNIX extra-firmware, https://github.com/ROCKNIX/extra-firmware, folder SM8550/qcom/sm8550/ayaneo/ (audio and compute processors) and SM8550/ath12k (Wi-Fi); graphics files from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/sm8550/a740_zap.mbn. linux-firmware.git has no folder for this maker under qcom/sm8550/.
- Note: The unofficial LineageOS was tested by its author on one console only.

<a id="ayaneo-pocket-evo"></a>
### AYANEO Pocket EVO

`ayaneo-pocket-evo`, Qualcomm Snapdragon G3x Gen 2 (SM8550 family)

- Android: [20250430](https://drive.google.com/file/d/1jOTOmZx_3DhKVOqw2aWDfCs5429WUEz1): type not stated, 3.3 GB, 2025-04-30 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). Local update package with tutorial; whether it is complete or a step is not stated.
- Android: [20250115](https://drive.google.com/file/d/1BNIVUjDPWAkR9U8p9dLSeNcTKXNj62DT): type not stated, 2.0 GB, 2025-01-15 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). Local update package with tutorial; whether it is complete or a step is not stated.
- Android: [20241121](https://drive.google.com/file/d/1Q5AgITTnz_9noGK6dRSgs8JmNh4tPgNI): full package, 2.4 GB, 2024-11-21 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). System package with flashing tool; the newest one for flashing.
- Chip firmware for a Linux build: ROCKNIX extra-firmware, https://github.com/ROCKNIX/extra-firmware, folder SM8550/qcom/sm8550/ayaneo/ (audio and compute processors) and SM8550/ath12k (Wi-Fi); graphics files from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/sm8550/a740_zap.mbn. linux-firmware.git has no folder for this maker under qcom/sm8550/.

<a id="ayaneo-pocket-micro"></a>
### AYANEO Pocket Micro

`ayaneo-pocket-micro`, MediaTek Helio G99

- Android: [20241120](https://drive.google.com/file/d/1KPpVTWkue0KbxrzvCuRpUPOFeTn5LWHI): full package, 1.7 GB, 2024-11-20 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). System package with flashing tool.

<a id="ayaneo-pocket-micro-2"></a>
### AYANEO Pocket Micro 2

`ayaneo-pocket-micro-2`, Qualcomm Snapdragon 865 class (reported as Snapdragon 865)

- Android: [202610271814](https://drive.google.com/file/d/1q5KkZVSYOGRwPj9yn1A4FZgKqgIaR6Ay): full package, 1.5 GB, 2026-10-27 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). AR18-user-202610271814.zip, flashing package from the international page.
- Android: [V1.0.10.CN_20260814_151717](https://pan.baidu.com/s/1i29c-jLpUwpgyfP97BflEQ?pwd=njp3): full package, 2026-08-14 (file date), from the maker, link not checked. [Page](https://ayaneo.com.cn/support/download). Flashing package for the Chinese system. Listed on the Chinese support page only, as a Baidu share (code is in the link); the content of the share was not checked.
- Note: The Chinese page also lists 20260710. AYANEO itself speaks only of a customised chip in the Snapdragon 865 class. The source of the Linux firmware files was not researched for this model.

<a id="ayaneo-pocket-micro-classic"></a>
### AYANEO Pocket Micro Classic

`ayaneo-pocket-micro-classic`, MediaTek Helio G99

- Android: [20250924](https://drive.google.com/drive/folders/1W17F-vdO2YpnLqCOC41xdh5L1jPQFlXz): full package, 1.6 GB, 2025-09-24 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). M8168_AR05S_V02_20250924_user.zip in a folder with SP Flash Tool, driver and guide.
- Note: No custom firmware found.

<a id="ayaneo-pocket-play"></a>
### AYANEO Pocket PLAY

`ayaneo-pocket-play`, MediaTek Dimensity 9300

- No original firmware found.
- Note: No original firmware found (searched: international and Chinese AYANEO download pages, web search). No custom firmware found.

<a id="ayaneo-pocket-s2"></a>
### AYANEO Pocket S2 / S2 Pro

`ayaneo-pocket-s2`, Qualcomm Snapdragon G3 Gen 3 (SM8650 family)

- Android: [20250829.1303](https://drive.google.com/file/d/17baiGM0yKhmKpaEfE9DAmBjA7cuPfomZ): full package, 3.9 GB, 2025-08-29 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). For the Qualcomm rescue mode (QFIL); wipes the device.
- Android: [20250829.1303](https://drive.google.com/file/d/1-PbSI8SqY-u-lqywaxEiyzB_4S0llJOj): full package, 3.3 GB, 2025-08-29 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). Same version as a complete package for the local update.
- Android: [20250612.0115](https://drive.google.com/file/d/1Rlbh-XeQCnrGxXP1U0dIXgeYvObcAeNt): full package, 3.9 GB, 2025-06-12 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). The page calls it an OTA package, but the file name is that of a rescue-mode package.
- Chip firmware for a Linux build: ROCKNIX extra-firmware, https://github.com/ROCKNIX/extra-firmware, folder SM8650/qcom/sm8650/ayaneo/ps2/; linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/) has a folder qcom/sm8650/ayaneo/ps2/ too, but it holds only the audio topology file.
- Note: The maker's page does not say whether the S2 Pro needs a different package.

<a id="ayaneo-pocket-s"></a>
### AYANEO Pocket S (1K and 2K)

`ayaneo-pocket-s`, Qualcomm Snapdragon G3x Gen 2 (SM8550 family)

- Android: [20241210](https://drive.google.com/file/d/1AUEiE-rv2XPMM7Kt6tNoeusTATUH6Pur): type not stated, 1.9 GB, 2024-12-10 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). Local update package with tutorial; whether it is complete or a step is not stated.
- Android: [20240705.100451](https://drive.google.com/drive/folders/1aweUpw-I7ArQomfQHXFlBR8McHIqlQwz): full package, 2.3 GB, 2024-07-05 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). For the Qualcomm rescue mode (QFIL); wipes the device. Folder with flash tool, driver and guide.
- Android: [20240705](https://drive.google.com/drive/folders/1_RHXG4cN2UzDHHWBvRGqEIkhTU_VdYu9): update only, 65 MB, 2024-07-05 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). Incremental step update; the starting version is not named.
- Chip firmware for a Linux build: ROCKNIX extra-firmware, https://github.com/ROCKNIX/extra-firmware, folder SM8550/qcom/sm8550/ayaneo/ (audio and compute processors) and SM8550/ath12k (Wi-Fi); graphics files from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/sm8550/a740_zap.mbn. linux-firmware.git has no folder for this maker under qcom/sm8550/.
- Note: ROCKNIX has separate files for the 1K and the 2K screen version.

<a id="ayaneo-pocket-s-mini"></a>
### AYANEO Pocket S Mini

`ayaneo-pocket-s-mini`, Qualcomm Snapdragon G3x Gen 2 (SM8550 family)

- Android: [20260124.082451](https://drive.google.com/file/d/1U309ovHXi_FAKM75za-zU6pF-TbEWPp4): full package, 3.9 GB, 2026-01-24 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). For the Qualcomm rescue mode (QFIL); wipes the device.
- Chip firmware for a Linux build: ROCKNIX extra-firmware, https://github.com/ROCKNIX/extra-firmware, folder SM8550/qcom/sm8550/ayaneo/ (audio and compute processors) and SM8550/ath12k (Wi-Fi); graphics files from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/sm8550/a740_zap.mbn. linux-firmware.git has no folder for this maker under qcom/sm8550/.

<a id="ayaneo-pocket-vert"></a>
### AYANEO Pocket VERT

`ayaneo-pocket-vert`, Qualcomm Snapdragon 8+ Gen 1

- Android: [20261209](https://pan.baidu.com/s/12iqNbzclqZA_Cx9y-iS14Q?pwd=jsw4): full package, 2026-12-09 (file date), from the maker, link not checked. [Page](https://ayaneo.com.cn/support/download). Flashing package; wipes the device. Listed on the Chinese support page only, as a Baidu share (code is in the link); the content of the share was not checked.
- Note: The international download page has no entry for this model. No custom firmware found.

<a id="ayn-loki-zero"></a>
### AYN Loki Zero

`ayn-loki-zero`, AMD (x86-64)

- No original firmware found.
- Note: A Windows PC handheld, listed only as a Linux target. AYN offers a Windows 11 driver package (952 MB, on its firmware page), not a firmware image.

<a id="ayn-odin-2"></a>
### AYN Odin 2

`ayn-odin-2`, Qualcomm Snapdragon 8 Gen 2 (QCS8550)

- Android: 1.0.0.387: only over the air or announced, no file found, 2025-09-10, from the maker. [Page](https://github.com/ChimeraGaming/AYN-OTA-Changelogs/blob/main/Odin_2.md). Newest version in a community-kept list of AYN updates; no file is linked there.
- Android: [no version given (2023)](https://droix.net/knowledge-base/kb-dl/ayn-ayn-odin-2-firmware/Unversioned/): full package, 2023-12-20 (file date), third party, link not checked. [Page](https://droix.net/knowledge-base/device/ayn-odin-2/). Dealer copy (DROIX), described as a reset to factory state, not an update. The link first asks the visitor to accept a risk notice, so the file behind it was not checked.
- Chip firmware for a Linux build: ROCKNIX extra-firmware, https://github.com/ROCKNIX/extra-firmware, folder SM8550/qcom/sm8550/ayn/odin2/ (audio and compute processors) and SM8550/ath12k (Wi-Fi); graphics files from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/sm8550/a740_zap.mbn. linux-firmware.git has no folder for this maker under qcom/sm8550/.
- Note: AYN's firmware page has nothing for this model.

<a id="ayn-odin-2-mini"></a>
### AYN Odin 2 Mini

`ayn-odin-2-mini`, Qualcomm Snapdragon 8 Gen 2 (QCS8550)

- No original firmware found.
- Chip firmware for a Linux build: ROCKNIX extra-firmware, https://github.com/ROCKNIX/extra-firmware, folder SM8550/qcom/sm8550/ayn/odin2mini/ (audio and compute processors) and SM8550/ath12k (Wi-Fi); graphics files from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/sm8550/a740_zap.mbn. linux-firmware.git has no folder for this maker under qcom/sm8550/.
- Note: No original firmware found (searched: AYN firmware page, community list of AYN updates, DROIX, web search).

<a id="ayn-odin-2-portal"></a>
### AYN Odin 2 Portal

`ayn-odin-2-portal`, Qualcomm Snapdragon 8 Gen 2 (QCS8550)

- Android: 1.0.0.452: only over the air or announced, no file found, 2026-08-27, from the maker. [Page](https://github.com/ChimeraGaming/AYN-OTA-Changelogs/blob/main/Odin_2.md). Targeted update: the list says it is not sent to everyone and must be requested from AYN with the serial number.
- Android: 1.0.0.338: only over the air or announced, no file found, 2026-03-24, from the maker. [Page](https://github.com/ChimeraGaming/AYN-OTA-Changelogs/blob/main/Odin_2.md). Newest version before the targeted one; no file is linked.
- Chip firmware for a Linux build: ROCKNIX extra-firmware, https://github.com/ROCKNIX/extra-firmware, folder SM8550/qcom/sm8550/ayn/odin2portal/ (audio and compute processors) and SM8550/ath12k (Wi-Fi); graphics files from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/sm8550/a740_zap.mbn. linux-firmware.git has no folder for this maker under qcom/sm8550/.
- Note: No downloadable original firmware found; AYN's firmware page has nothing for this model.

<a id="ayn-odin-3"></a>
### AYN Odin 3

`ayn-odin-3`, Qualcomm Snapdragon 8 Elite (CQ8725S)

- Android: 1.0.0.187: only over the air or announced, no file found, 2026-06-17, from the maker. [Page](https://www.notebookcheck.net/AYN-Odin-3-and-Retroid-Pocket-6-get-new-software-updates.1325775.0.html). Version read at Notebookcheck; the date comes from the community list of AYN updates, which gives this update without a number.
- Chip firmware for a Linux build: ROCKNIX extra-firmware, https://github.com/ROCKNIX/extra-firmware, folder SM8750/qcom/sm8750/ayn/odin3/ and SM8750/ath12k (Wi-Fi); graphics files from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/sm8750/gen80000_zap.mbn.
- Note: No downloadable original firmware found; AYN's firmware page has nothing for this model.

<a id="ayn-odin-3-portal"></a>
### AYN Odin 3 Portal

`ayn-odin-3-portal`, Qualcomm Dragonwing Q-8750 (CQ8725S)

- Android: 1.0.0.259 (inferred): only over the air or announced, no file found, 2026-12-02, third party. Named in a third party list of over the air updates.
- Android: 1.0.0.259: only over the air or announced, no file found, 2026-12-02, from the maker. [Page](https://github.com/ChimeraGaming/AYN-OTA-Changelogs/blob/main/Odin_3.md). From a community-kept list of AYN updates; no file is linked there.
- Chip firmware for a Linux build: ROCKNIX extra-firmware, https://github.com/ROCKNIX/extra-firmware, folder SM8750/qcom/sm8750/ayn/odin3/ and SM8750/ath12k (Wi-Fi); graphics files from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/sm8750/gen80000_zap.mbn. That folder is made for the Odin 3; none for the Portal was found.
- Note: No downloadable original firmware found. The ROCKNIX release of 2026-12-02 does not name this model.

<a id="ayn-odin"></a>
### AYN Odin (Base / Pro / 256)

`ayn-odin`, Qualcomm Snapdragon 845 (SDM845)

- Android: [M0 (no version given)](https://drive.google.com/file/d/1GYJnVKNES_zY3R0jH1d3ijPla8FNUtH9): full package, 1.2 GB, from the maker, link opens. [Page](https://www.ayntec.com/pages/software). SD845-M0.rar. AYN offers these files only as a rescue when over-the-air updating fails; the page names no version. Choose M0 or M2 by the build number of the device.
- Android: [M2 (no version given)](https://drive.google.com/file/d/1uhBt0CBcftNFwZ0dIN1-s70wLm_crAzM): full package, 1.2 GB, from the maker, link opens. [Page](https://www.ayntec.com/pages/software). SD845-M2.rar. AYN offers these files only as a rescue when over-the-air updating fails; the page names no version. Choose M0 or M2 by the build number of the device.
- Chip firmware for a Linux build: linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/sdm845/ plus ath10k/WCN3990; ROCKNIX takes everything for this chip from there (its SDM845 build uses no extra firmware package).
- Note: Two board revisions, M0 and M2, each with its own firmware and its own LineageOS build (odin_m0 and odin_m2, both LineageOS 22.2). Flash tool and instructions: https://drive.google.com/file/d/1opc72SdyoNEE0LzSUJ-HUzmnP7J09UVP (54 MB, link alive).

<a id="ayn-odin-lite"></a>
### AYN Odin Lite

`ayn-odin-lite`, MediaTek Dimensity 900

- Android: [M0 (no version given)](https://drive.google.com/file/d/1IwWccuTPH4dKaoPr5nq5Q_jS3s6v8E2h): full package, 2.1 GB, from the maker, link opens. [Page](https://www.ayntec.com/pages/software). Lite M0.zip. AYN offers these files only as a rescue when over-the-air updating fails; the page names no version. Choose M0 or M2 by the build number of the device.
- Android: [M2 (no version given)](https://drive.google.com/file/d/12fss4yfklnQssaAWEPjmuelzfivu4EuL): full package, 2.1 GB, from the maker, link opens. [Page](https://www.ayntec.com/pages/software). Lite M2.zip. AYN offers these files only as a rescue when over-the-air updating fails; the page names no version. Choose M0 or M2 by the build number of the device.
- Note: No custom firmware found. Flash tool and instructions are linked on the same AYN page.

<a id="ayn-thor"></a>
### AYN Thor (Base / Pro / Max)

`ayn-thor`, Qualcomm Snapdragon 8 Gen 2 (QCS8550)

- Android: [1.0.0.492](https://drive.google.com/file/d/1kG1099dGDLEK4edC9TIyNgSujbUiWfGj): full package, 1.8 GB, 2026-12-16, from the maker, link opens. [Page](https://github.com/ChimeraGaming/AYN-OTA-Changelogs/blob/main/Thor.md). Thor_20261211_ota.zip, installed with Settings > System > Thor OTA > Local Update. The community list calls this Drive link official; AYN's own page does not carry it. DROIX describes the package as the complete firmware, not a step update. Not for the Thor Lite.
- Android: [1.0.0.492](https://droix.net/knowledge-base/kb-dl/ayn-thor-firmware/V1.0.0.492/): full package, 2 GB, 2026-12-17 (file date), third party, link not checked. [Page](https://droix.net/knowledge-base/article/how-to-update-the-ayn-thor-firmware/). Dealer copy of the same file (DROIX) with instructions; the link first asks the visitor to accept a risk notice.
- Chip firmware for a Linux build: ROCKNIX extra-firmware, https://github.com/ROCKNIX/extra-firmware, folder SM8550/qcom/sm8550/ayn/thor/ (audio and compute processors) and SM8550/ath12k (Wi-Fi); graphics files from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/sm8550/a740_zap.mbn. linux-firmware.git has no folder for this maker under qcom/sm8550/.
- Note: The LineageOS codename is odin2thor. The LineageOS target called "thor" is a different device (Snapdragon 8+ Gen 1, 2022), not this handheld. No package for the Qualcomm rescue mode was found.

<a id="ayn-thor-lite"></a>
### AYN Thor Lite

`ayn-thor-lite`, Qualcomm Snapdragon 865 (SM8250)

- No original firmware found.
- Chip firmware for a Linux build: linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/sm8250/ (adsp, cdsp, a650_zap; the sensor core file slpi comes from qcom/sm8250/Thundercomm/RB5/) plus ath11k/QCA6390. Speaker file from ROCKNIX extra-firmware, https://github.com/ROCKNIX/extra-firmware, SM8250/qcom/sm8250/ayn/thor/.
- Note: No original firmware found (searched: AYN firmware page, community list of AYN updates, DROIX, web search). The Thor package 1.0.0.492 is not for this model.

<a id="batlexp-g350"></a>
### BatleXP G350

`batlexp-g350`, Rockchip RK3326

- No original firmware found.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: No original firmware found (searched: batlexp.com, web, GitHub, archive.org); a review site states that no clean original image is offered. ROCKNIX's sources contain a device file, but its device list does not name the G350.

<a id="bittboy-pocketgo"></a>
### PocketGo

`bittboy-pocketgo`, Allwinner F1C100s

- No original firmware found.
- Note: No original firmware found (searched: bittboy.com, MiyooCFW's file collection, web). The dumps listed at the New BittBoy are not marked for the PocketGo.

<a id="bittboy-pocketgo-2"></a>
### PocketGo 2

`bittboy-pocketgo-2`, Ingenic JZ4770 (inferred)

- Linux: [miyoo_clean_image_12_15_2019-2](https://rs97.bitgala.xyz/Pocketgo%202/firmware/miyoo_clean_image_12_15_2019-2.7z): full package, 2019-12-15 (file date), third party, link **dead**. [Page](https://github.com/retrogamehandheld/PocketGo2/wiki/Firmware-and-software-updates). The server did not answer. The date is read from the file name.
- Note: Also sold as PlayGo. The chip name is inferred. According to the linked wiki, the V2 without a Menu button uses RG-350 firmware.

<a id="data-frog-sf2000"></a>
### Data Frog SF2000

`data-frog-sf2000`, HCSEMI B210 (MIPS)

- Other: [1.71](https://github.com/Dteyn/Datafrog_SF2000_Vanilla/releases/tag/v1.71): full package, 129 MB, 2023-10-13 (file date), third party, link opens. Copy of the original SD card without games. The date is the build date. This card image may include games: only the page that links it is named.
- Other: [1.71](https://github.com/Dteyn/Datafrog_SF2000_Vanilla/releases/download/v1.71/bisrv-v1.71-10_13.zip): update only, 4.6 MB, 2023-10-13 (file date), third party, link opens. [Page](https://github.com/Dteyn/Datafrog_SF2000_Vanilla/releases/tag/v1.71). Only the main program file.
- Note: The maker gave its own download link only in a video description. It runs neither Linux nor Android. Background: https://vonmillhausen.github.io/sf2000/.

<a id="funkey-s"></a>
### FunKey S

`funkey-s`, Allwinner V3s

- Linux: [2.3.0](https://github.com/FunKey-Project/FunKey-OS/releases/download/FunKey-OS-2.3.0/FunKey-sdcard-2.3.0.img): full package, 337 MB, 2021-06-25, from the maker, link opens. [Page](https://github.com/FunKey-Project/FunKey-OS/releases/tag/FunKey-OS-2.3.0). SD card image.
- Linux: [2.3.0](https://github.com/FunKey-Project/FunKey-OS/releases/download/FunKey-OS-2.3.0/FunKey-rootfs-2.3.0.fwu): update only, 135 MB, 2021-06-25, from the maker, link opens. [Page](https://github.com/FunKey-Project/FunKey-OS/releases/tag/FunKey-OS-2.3.0). Update file.
- Chip firmware for a Linux build: The maker publishes the complete build system at https://github.com/FunKey-Project/FunKey-OS.
- Note: The maker's system is open source.

<a id="gcw-zero"></a>
### GCW Zero

`gcw-zero`, Ingenic JZ4770

- Linux: 20140820: type not stated, 2014-08-20 (file date), third party. [Page](https://drivers.softpedia.com/get/gaming-consoles/GCW-Zero/GCW-Zero-Game-Console-Firmware-20140820.shtml). Version seen in a search result only; the page refused the automated check.
- Note: The maker's domain gcw-zero.com now belongs to an unrelated site.

<a id="gameforce-ace"></a>
### GameForce Ace

`gameforce-ace`, Rockchip RK3588S

- No original firmware found.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin), the Mali GPU firmware mali_csffw.bin from https://github.com/JeffyCN/mirrors (firmware/g610) and the ap6256/ap6611s Wi-Fi firmware from https://github.com/armbian/firmware, as used in the ROCKNIX RK3588 sources.
- Note: No original firmware found (searched: web search, reseller pages; the maker's site gameforce.fun is now a parked domain for sale). It shipped with an Android system based on LineageOS. The ROCKNIX wiki marks the device as work in progress.

<a id="gameforce-chi"></a>
### GameForce Chi

`gameforce-chi`, Rockchip RK3326

- No original firmware found.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin); Wi-Fi firmware for ESP8089 modules from https://github.com/armbian/firmware, other Wi-Fi chips from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), as used in the ROCKNIX RK3326 sources.
- Note: No original firmware found (searched: web search, GitHub, archive.org; the maker's site gameforce.fun is now a parked domain for sale). A small file update1.zip (2022-03-28) stands at https://github.com/slaminger/Chi-Updates; what it changes is unclear. The ROCKNIX sources contain a device file for it, but no release names it.

<a id="gamemt-e5"></a>
### GameMT E5

`gamemt-e5`, not confirmed

- No original firmware found.
- Note: No original firmware found (searched: archive.org, GitHub, web search; the maker's site did not answer).

<a id="gamemt-e5-plus"></a>
### GameMT E5 Plus

`gamemt-e5-plus`, Rockchip RK3566

- Android: [241224 (v2, Chinese, Google apps)](https://drive.google.com/file/d/1Ck8I79lqLvlisPOtis6Zvp3gAQhHHlsw/view): full package, 908 MB, 2024-12-24, third party, link opens. [Page](https://drive.google.com/drive/folders/1fhtvCX77iy6DeuCIb02hqX1nA0DNsPEx). Android 11 64-bit. Date from the file name; uploaded 2024-12-28. The folder may be the maker's own, but its owner is not confirmed.
- Android: [2401021 (Google apps)](https://drive.google.com/file/d/1yFCS1BmYdKQFCZvEw0-ENB55k1FW1T9I/view): full package, 792 MB, 2024-11-16 (file date), third party, link opens. [Page](https://drive.google.com/drive/folders/1fhtvCX77iy6DeuCIb02hqX1nA0DNsPEx). Android 11 64-bit. The number in the file name is not a clear date, so the file date is given.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin); Wi-Fi firmware from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), as used in the ROCKNIX RK3566 sources.
- Note: The maker's site gamemt.net did not answer; an archived copy of its front page (2025) lists Android and Linux system files for this device, but their pages could not be opened. The Android folder is linked from a third-party guide (https://github.com/game-de-it/GameMT) that names the maker's site as its source; no Linux package was found.

<a id="gamemt-e5-ultra"></a>
### GameMT E5 Ultra

`gamemt-e5-ultra`, Unisoc T620

- No original firmware found.
- Note: No original firmware found (searched: archive.org, GitHub, web search; the maker's site did not answer). Ships with Android 14. No custom firmware found.

<a id="gamemt-e6"></a>
### GameMT E6

`gamemt-e6`, Rockchip RK3326

- Linux: 240316 (new display): full package, 395 MB, 2024-03-16, third party. [Page](https://archive.org/details/gameMT_E6_firmware). Only for devices with the new display. Date from the file name.
- Linux: 240316 (old display): full package, 408 MB, 2024-03-16, third party. [Page](https://archive.org/details/gameMT_E6_firmware). Only for devices with the old display. Date from the file name.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin); Wi-Fi firmware for ESP8089 modules from https://github.com/armbian/firmware, other Wi-Fi chips from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), as used in the ROCKNIX RK3326 sources.
- Note: The maker's site gamemt.net did not answer; an archived copy of its front page (2025) lists a Linux system file for this device, but its page could not be opened. Two display versions exist and the firmware must match. The same item holds another package for new displays from February 2024 on (820 MB). No custom firmware found.

<a id="gamemt-e6-max"></a>
### GameMT E6 Max

`gamemt-e6-max`, Allwinner A527

- Android: [V2.1P](https://github.com/TheGammaSqueeze/GammaOSNext/releases/download/v.1.0.0-GAMEMTE6MAX/a527_android13_pro2_card0_secure_E6_V2.1P.img) (inferred): full package, 1663 MB, 2025-08-15 (file date), third party, link opens. [Page](https://github.com/TheGammaSqueeze/GammaOSNext/releases/tag/v.1.0.0-GAMEMTE6MAX). Android 13 image kept by the GammaOS project to restore a broken device. That it is the maker's unchanged image is inferred from the file name. The date is the upload date.
- Note: The maker's site did not answer. There are models with and without Bluetooth.

<a id="gamemt-e6-plus"></a>
### GameMT E6 Plus

`gamemt-e6-plus`, Rockchip RK3566

- Android: [Android 13 (with Google apps)](https://archive.org/details/stock-linux-002) (inferred): full package, 927 MB, 2025-01-28 (file date), third party, link opens. Upload date, no version number. It is not confirmed that this Android 13 build comes from the maker. Not shown to be free of games or personal data: only the listing page is linked.
- Android: Android 11 64-bit: full package, 1349 MB, 2025-01-27 (file date), third party. [Page](https://archive.org/details/stock-linux-002). Upload date; the uploader calls the build 0628.
- Linux: [Stock_Linux-002](https://archive.org/download/stock-linux-002/Stock_Linux-002.rar): full package, 2340 MB, 2025-01-27 (file date), third party, link opens. [Page](https://archive.org/details/stock-linux-002). Upload date, no version number.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin); Wi-Fi firmware from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), as used in the ROCKNIX RK3566 sources.
- Note: The maker's site gamemt.net did not answer; an archived copy of its front page (2025) lists Android and Linux system files for this device, but their pages could not be opened. The files found are third-party copies.

<a id="gkd-350h"></a>
### GKD 350H

`gkd-350h`, Ingenic X1830 (from a third-party database, not confirmed)

- No original firmware found.
- Note: No original firmware found (searched: web search, shared folder 'GKD Stock OS'). No custom firmware found.

<a id="gkd-350h-ultra"></a>
### GKD 350H Ultra

`gkd-350h-ultra`, Rockchip RK3576S

- No original firmware found.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin), as used in the ROCKNIX RK3576 sources, which list no extra firmware package for this chip.
- Note: No original firmware found (searched: web search, shared folder 'GKD Stock OS', GammaOS release page). A review says that it ships with the maker's own build of ROCKNIX; the official ROCKNIX release 20261202 does not name it. GammaOS runs from microSD and leaves the internal system untouched.

<a id="gkd-bubble"></a>
### GKD Bubble

`gkd-bubble`, Rockchip RK3566

- Linux: [5.3](https://drive.google.com/drive/folders/1Dqr9037_jvCX2-VJsg-1xE2EhrN421Oz): full package, 2.5 GB, 2024-10-21, third party, link opens. In the shared folder 'GKD Stock OS'; whether the folder belongs to the maker is not confirmed. Date from the file name. A system archive not shown to be free of games: only the listing page is linked.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin); Wi-Fi firmware from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), as used in the ROCKNIX RK3566 sources.
- Note: No download page of the maker found.

<a id="gkd-mini"></a>
### GKD Mini

`gkd-mini`, not confirmed

- No original firmware found.
- Note: No original firmware found (searched: web search, shared folder 'GKD Stock OS'): the folder 'GKDmini-IUX2.0-English system 2023.12' exists but is empty. The same place holds wd2-iux.7z (3.3 GB, 2024-04-02); which device 'WD2' means is unclear.

<a id="gkd-mini-plus"></a>
### GKD Mini Plus

`gkd-mini-plus`, Rockchip RK3566

- Linux: [5.3](https://drive.google.com/drive/folders/1Dqr9037_jvCX2-VJsg-1xE2EhrN421Oz): full package, 2.6 GB, 2024-10-24, third party, link opens. In the shared folder 'GKD Stock OS'; whether the folder belongs to the maker is not confirmed. Date from the file name; the file itself is dated 2024-10-26. A system archive not shown to be free of games: only the listing page is linked.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin); Wi-Fi firmware from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), as used in the ROCKNIX RK3566 sources.
- Note: No download page of the maker found.

<a id="gkd-pixel"></a>
### GKD Pixel

`gkd-pixel`, Ingenic MIPS (exact chip not confirmed)

- Linux: [2024-01-29](https://github.com/game-de-it/testrepo/releases/tag/GKDpixel_ENG_StockOS-2024-01-29): full package, 2.9 GB (3 parts), 2024-01-29, third party, link opens. English original system; the same parts stand in the shared folder https://drive.google.com/drive/folders/1TfFVNBiJbW3Px_ULA4JIyP-BsBHSaXIX. The date is the version in the file name.
- Note: No download page of the maker found; only third-party copies.

<a id="gkd-pixel-2"></a>
### GKD Pixel 2

`gkd-pixel-2`, Rockchip RK3326S

- Linux: 2025.1.23: full package, about 44 GB (6 parts), 2025-02-14 (file date), third party. [Page](https://retrohandhelds.gg/gkd-pixel-2-setup-guide/). Integration pack in English for a 64 GB card. Its size suggests that games are included, so no direct link is given. The folder is labelled 2025.2.1, the files 2025.1.23.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin); Wi-Fi firmware for ESP8089 modules from https://github.com/armbian/firmware, other Wi-Fi chips from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), as used in the ROCKNIX RK3326 sources.
- Note: No download page of the maker found. The original system (IUX) is based on ROCKNIX. A base system taken from the original, without the maker's label, is at https://github.com/spruceUI/pixel2-base/releases.

<a id="gpd-xd"></a>
### GPD XD

`gpd-xd`, Rockchip RK3288 (inferred)

- No original firmware found.
- Note: Which of the eight files is the newest is open. The chip is from general knowledge. Custom firmware was not researched in depth; none was found. GPD's page links unlabelled archives beside game packs; no direct link is given.

<a id="gpd-xd-plus"></a>
### GPD XD Plus

`gpd-xd-plus`, MediaTek MT8176 (inferred)

- Android: [1.14](https://drive.google.com/file/d/1Mksl-gFWAJN1KsWKeiI6834hFHAVkieS/view): full package, 2.6 GB, 2019-07-24, from the maker, link opens. [Page](https://www.gpd.hk/gpdxdplusfirmware). Only for the newer board called VR. Date from the file name.
- Android: [1.13](https://drive.google.com/file/d/1c9zZRuCj1PWzLkLvMqhSWlvDNb3Ei7o9/view): update only, 1.3 GB, from the maker, link opens. [Page](https://www.gpd.hk/gpdxdplusfirmware). Over-the-air package for the board called VR; the version it starts from is not stated.
- Note: The firmware found is only for the newer VR board, not for older boards. The chip is from general knowledge.

<a id="gpd-xp"></a>
### GPD XP

`gpd-xp`, MediaTek Helio G95 (inferred)

- Android: [1.41](https://drive.google.com/file/d/1T9xdAigKmxoEHiv2L3p07QXQWIc81SQf/view): full package, 2.7 GB, 2022-03-24, from the maker, link opens. [Page](https://www.gpd.hk/gpdxpfirmware). Date from the page; the file name carries the build date 2022-02-16.
- Note: The chip is from general knowledge. No custom firmware found.

<a id="gpd-xp-plus"></a>
### GPD XP Plus

`gpd-xp-plus`, MediaTek Dimensity 1200 (inferred)

- Android: [1.07](https://drive.google.com/file/d/155fjm3zTaEgAAgiUxuNxw7AXleTmpSRB/view): full package, 4.3 GB, 2022-08-21, from the maker, link opens. [Page](https://www.gpd.hk/gpdxpplusfirmware). The page says 2022-08-21, the file name 20220825.
- Note: The chip is from general knowledge. No custom firmware found.

<a id="odroid-go"></a>
### Odroid Go (ESP32)

`odroid-go`, Espressif ESP32

- Other: [Go-Play 20181004](https://github.com/OtherCrashOverride/go-play/releases/download/20181004/Go-Play.fw): type not stated, 3.5 MB, 2018-10-04, third party, link opens. [Page](https://github.com/OtherCrashOverride/go-play/releases). Emulator firmware for the device, published on a developer's GitHub account; its standing as original firmware could not be confirmed because Hardkernel's site refused the automated check.
- Other: base firmware 20181001: full package, 302 KB, 2018-10-01, third party. [Page](https://github.com/OtherCrashOverride/odroid-go-firmware/releases/tag/20181001). Start and update program for the internal memory, published on the same developer's account.
- Note: Microcontroller device; it runs neither Linux nor Android.

<a id="odroid-go-advance"></a>
### Odroid Go Advance / Black Edition

`odroid-go-advance`, Rockchip RK3326

- Linux: Ubuntu 20.04 with EmulationStation: full package, 2020-05-03 (announced), from the maker. [Page](https://wiki.odroid.com/odroid_go_advance/os_image/ubuntu_es). Hardkernel's servers refused the automated check, so version, file name and size could not be read.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: The Black Edition is hardware revision 1.1 with Wi-Fi (inferred); both use the same image page.

<a id="odroid-go-super"></a>
### Odroid Go Super

`odroid-go-super`, Rockchip RK3326

- Linux: 2.0 (Ubuntu 20.04 with EmulationStation): full package, 2020-12-22 (announced), from the maker. [Page](https://wiki.odroid.com/odroid_go_advance/os_image/ubuntu_es). Version named in a press report. Hardkernel's servers refused the automated check, so version, file name and size could not be read.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: Shares its image page with the Odroid Go Advance.

<a id="odroid-go-ultra"></a>
### Odroid Go Ultra

`odroid-go-ultra`, Amlogic S922X

- Linux: Ubuntu with EmulationStation: full package, from the maker. [Page](https://wiki.odroid.com/odroid_go_ultra/os_image/ubuntu_es). Hardkernel's servers refused the automated check, so version, file name and size could not be read. A separate recovery image is at https://wiki.odroid.com/odroid_go_ultra/os_image/recovery.
- Chip firmware for a Linux build: ROCKNIX's S922X build uses boot files from https://github.com/LibreELEC/amlogic-boot-fip and the general linux-firmware.git (git.kernel.org); it adds no extra firmware for this device.
- Note: The page address is named in Hardkernel's own guide.

<a id="konkr-pocket-advance"></a>
### KONKR Pocket ADVANCE

`konkr-pocket-advance`, MediaTek Helio G90T

- Android: [20260918](https://drive.google.com/file/d/1S3IVwc0tLYlrfT1Zn-LGnFnzW2oyCMVQ): full package, 1.3 GB, 2026-09-18 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). BW03_20260918-260918_1704.zip, for SP Flash Tool. Flash guide on the same page.
- Android: [20260730](https://drive.google.com/file/d/1T_mfFWEl7xGJZNPG5JHQyYGbTsHxfLKX): full package, 2026-07-30 (file date), from the maker, link **dead**. [Page](https://www.ayaneo.com/support/download). "Fastboot ROM"; the Drive link answers "not found" (404).
- Android: [20260730](https://pan.baidu.com/s/1HIKBpiLob2MUd1XypTqjuQ?pwd=nrwy): full package, 2026-07-30 (file date), from the maker, link not checked. [Page](https://ayaneo.com.cn/support/download). Flashing package of the same date. Listed on the Chinese support page only, as a Baidu share (code is in the link); the content of the share was not checked.
- Note: GammaOS Pico replaces the boot loader and plays games without Android; its author calls it experimental.

<a id="konkr-pocket-block"></a>
### KONKR Pocket BLOCK

`konkr-pocket-block`, MediaTek Helio G85

- Android: [20261022](https://drive.google.com/file/d/1OPQQmcfm2jRFMJpBETGUk3SGVKO9rUuZ): full package, 1.1 GB, 2026-10-22 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). M8695_BW01_V02_20261022_user.zip, for SP Flash Tool. Flash guide on the same page.
- Android: [20261014](https://pan.baidu.com/s/1RDMM00u_u50s1lyRDCTydw?pwd=fzbx): full package, 2026-10-14 (file date), from the maker, link not checked. [Page](https://ayaneo.com.cn/support/download). Older flashing package. Listed on the Chinese support page only, as a Baidu share (code is in the link); the content of the share was not checked.

<a id="konkr-pocket-fit"></a>
### KONKR Pocket FIT

`konkr-pocket-fit`, Qualcomm Snapdragon G3 Gen 3 (SM8650 family)

- Android: [20251226.0651](https://drive.google.com/drive/folders/1aW26yzBet-497ec_sm9xqXt8WHsiDjNy): full package, 4.1 GB, 2025-12-26 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). For the Qualcomm rescue mode (QFIL); wipes the device. Folder with flash tool, driver and guide.
- Android: [20251226](https://drive.google.com/drive/folders/1LQY7r3HS6aL8jXn8aY77wjccbxTQTI8F): full package, 3.5 GB, 2025-12-26 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). AR14_20251226_OTA-user.zip, same version as a complete package for the local update.
- Chip firmware for a Linux build: ROCKNIX extra-firmware, https://github.com/ROCKNIX/extra-firmware, folder SM8650/qcom/sm8650/ayaneo/ps2/; linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/) has a folder qcom/sm8650/ayaneo/ps2/ too, but it holds only the audio topology file. ROCKNIX uses the Pocket S2 files for this device.
- Note: The Chinese page still lists the older version 20251010.

<a id="konkr-pocket-fit-elite"></a>
### KONKR Pocket FIT Elite

`konkr-pocket-fit-elite`, Qualcomm Snapdragon 8 Elite (SM8750 family)

- Android: [20260409.1746](https://drive.google.com/drive/folders/16bLAnrOMM--wA7MGTYx3NtEwpfdAEiL3): full package, 3.9 GB, 2026-04-09 (file date), from the maker, link opens. [Page](https://www.ayaneo.com/support/download). For the Qualcomm rescue mode (QFIL); wipes the device. Folder with flash tool, driver and guide.
- Android: [20260409](https://pan.baidu.com/s/1Il1WEJbrHDpfB04Hg97MXg?pwd=se9v): full package, 2026-04-09 (file date), from the maker, link not checked. [Page](https://ayaneo.com.cn/support/download). Same version as a complete package for the local update. Listed on the Chinese support page only, as a Baidu share (code is in the link); the content of the share was not checked.
- Chip firmware for a Linux build: ROCKNIX extra-firmware, https://github.com/ROCKNIX/extra-firmware, folder SM8750/qcom/sm8750/konkr/pfe/ and SM8750/ath12k (Wi-Fi); graphics files from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/sm8750/gen80000_zap.mbn.
- Note: The international page files it under the name AYANEO Pocket FIT Elite.

<a id="ktpocket-kt-r1"></a>
### KTPocket KT-R1

`ktpocket-kt-r1`, MediaTek Helio G99

- Android: [230726](https://drive.google.com/file/d/1SD--Ns0wbqkyk8FqrhD4hCi8Jgj3Sspy/view): full package, 1.8 GB, 2023-07-26, third party, link opens. [Page](https://github.com/TheGammaSqueeze/GammaOSNext/wiki/GammaOS-Next-Installation). KTR1_STOCK_230726.zip, linked by the GammaOS Next wiki; the date is read from the file name and is the only version mark.
- Note: No download offered by the maker: the download and news entries of the maker's site are switched off. Whether a newer version exists over the air is not known.

<a id="ktpocket-kt-r2"></a>
### KTPocket KT-R2

`ktpocket-kt-r2`, MediaTek Dimensity 7300

- No original firmware found.
- Note: No original firmware found (searched: the maker's site, GammaOS Next, web search). Earlier announced as KT-R1S. No custom firmware found.

<a id="logitech-g-cloud"></a>
### Logitech G Cloud

`logitech-g-cloud`, Qualcomm Snapdragon 720G (inferred)

- Android: SQ02K.00.230/003 (worldwide), SQ02K.50.230/003 (Europe): only over the air or announced, no file found, 2026-06-08, from the maker. [Page](https://support.logi.com/hc/en-au/articles/9770404580119-Logitech-G-Cloud-Update-Release-notes).
- Note: Updates come only over the air; no package found (searched: the maker's support pages, web search). The chip is from general knowledge. No custom firmware found.

<a id="magicx-mini-dream"></a>
### MagicX Mini Dream

`magicx-mini-dream`, MediaTek Dimensity 7300 (one of four announced versions)

- No original firmware found.
- Note: No original firmware found (searched: the maker's stock firmware page and GitHub pages, web search). Announced in 2026; no release date was known in October 2026.

<a id="magicx-mini-zero-28"></a>
### MagicX Mini Zero 28

`magicx-mini-zero-28`, Allwinner A133P

- Android: [2.1](https://github.com/Magicx-Breeze/Dawn/releases/tag/Mini28_V2.1): full package, 1309 MB, 2025-03-13, from the maker, link opens. Image for a 32 GB card; images for 64 GB (1314 MB) and 128 GB (1321 MB) stand beside it.
- Note: The launcher has its own newer update (Dawn 1.14, 2025-08-04, app only) on the same page. A later hardware revision, V2, is sold; whether the firmware fits both is not stated.

<a id="magicx-one-35"></a>
### MagicX One 35

`magicx-one-35`, not confirmed

- Android: [20260110 (0.1 beta)](https://github.com/Magicx-Breeze/One35/releases/tag/Firmware-update-0.1): update from 20251218, 3 MB, 2026-01-10, from the maker, link opens. Step update only.
- Note: Also called Touch One. No full package found (searched: the maker's GitHub pages and stock firmware page). A newer launcher update (Dawn 1.02 beta, 2026-01-27) is an app only. No custom firmware found.

<a id="magicx-xu10"></a>
### MagicX XU10

`magicx-xu10`, Rockchip RK3326

- No original firmware found.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin); Wi-Fi firmware for ESP8089 modules from https://github.com/armbian/firmware, other Wi-Fi chips from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), as used in the ROCKNIX RK3326 sources.
- Note: No original firmware found (searched: the maker's stock firmware page and GitHub pages, archive.org, web search). The maker's stock firmware page points to ROCKNIX 20250517 instead. The ROCKNIX wiki files the device under Powkiddy.

<a id="magicx-xu20-v32"></a>
### MagicX XU20 V32

`magicx-xu20-v32`, Allwinner A133P

- Android: [1](https://github.com/Magicx-Breeze/XU20_V32/releases/tag/XU20_v1): full package, 1393 MB, 2025-09-12, from the maker, link opens. Image for a 32 GB card; images for 64 GB (1397 MB) and 128 GB (1405 MB) stand beside it. The text of the release speaks of a September 12 update, later than the release date.
- Note: Also sold as XURetro XU20 V32. The maker also offers user and debug images for developers (2025-08-22).

<a id="magicx-xu-mini-m"></a>
### MagicX XU Mini M

`magicx-xu-mini-m`, Rockchip RK3326 or RK3562 (sources disagree)

- Linux: [2 (20240811)](https://github.com/game-de-it/XU_MINI_M/releases/tag/XU_MINI_M_StockOS_20240811): full package, 4319 MB (3 parts), 2024-08-11, third party, link opens. Based on AmberELEC. Date from the release name. Not shown to be free of games or personal data: only the listing page is linked.
- Linux: [1](https://github.com/game-de-it/XU_MINI_M/releases/tag/XU_MINI_M_StockOS): full package, 2024-08-02, third party, link opens.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin); Wi-Fi firmware for ESP8089 modules from https://github.com/armbian/firmware, other Wi-Fi chips from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), as used in the ROCKNIX RK3326 sources.
- Note: ROCKNIX treats the chip as RK3326, while the file names of plumOS and Moss say RK3562. The maker's stock firmware page (https://shop.magicx.team/pages/stock-firmware) offers no package of its own and points to ROCKNIX 20250517.

<a id="magicx-zero-40"></a>
### MagicX Zero 40

`magicx-zero-40`, Allwinner A133P

- Android: [1](https://github.com/Magicx-Breeze/Zero40/releases/tag/Zero40_V1): full package, 1467 MB, 2025-06-26, from the maker, link opens. Image for a 32 GB card; images for 64 GB (1471 MB) and 128 GB (1479 MB) stand beside it.
- Note: The launcher has its own newer update (Dawn 1.04, 2025-08-04, app only).

<a id="mangmi-air-x"></a>
### MANGMI Air X

`mangmi-air-x`, Qualcomm Snapdragon 662 (SM6115)

- Android: [1.1.14 (MQ65)](https://drive.google.com/file/d/1ljzXvfpOKgTC-O_QI4ZUDdAyFmkQmceW/view): full package, 2.8 GB, 2026-06-18, from the maker, link opens. [Page](https://mangmi.com/pages/download). Only for serial numbers starting with MQ65; the date is the build date in the file name, the file was uploaded on 2026-07-08.
- Android: [1.1.14 (MQ66)](https://drive.google.com/file/d/1ytMy3WH0MIgsSYYLy-UaDzPwdPOna9lZ/view): full package, 2.8 GB, 2026-06-18, from the maker, link opens. [Page](https://mangmi.com/pages/download). Only for serial numbers starting with MQ66; the date is the build date in the file name, the file was uploaded on 2026-07-08.
- Android: [1.1.6 (MQ65)](https://drive.google.com/file/d/1LclktORylP5bJonczY68BsrfZhCFQGP_/view): full package, 2.8 GB, 2026-05-06 (file date), from the maker, link opens. [Page](https://mangmi.com/pages/download).
- Android: [1.1.6 (MQ66)](https://drive.google.com/file/d/1tFy-rhxxPLeG6V4bZVPWV-KTB2nuNJSz/view): full package, 2026-05-07 (file date), from the maker, link opens. [Page](https://mangmi.com/pages/download).
- Android: [1.0.60 (MQ65)](https://drive.google.com/file/d/13Y9i1o2JHEsGBudlCUqdF1WX8ZDknpFQ/view): full package, 2.2 GB, 2025-12-02 (file date), from the maker, link opens. [Page](https://mangmi.com/pages/download).
- Android: [1.0.60 (MQ66)](https://drive.google.com/file/d/1vMqLFxaF6ZZxLUqPNly157vS-YMDcod8/view): full package, 2025-12-08 (file date), from the maker, link opens. [Page](https://mangmi.com/pages/download).
- Chip firmware for a Linux build: linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/): qcom/qrb4210 (audio DSP), qcom/a630_sqe.fw, qcom/venus-6.0/venus.mbn; the device-specific rest (a610_zap.mbn, cdsp.mbn, modem.mbn, Wi-Fi, audio amplifier and touch files) from https://github.com/ROCKNIX/extra-firmware (folder SM6115), as used by ROCKNIX.
- Note: Two hardware versions with separate firmware: the serial number prefix (MQ65 or MQ66) decides, and the wrong package may harm the device. ROCKNIX and Batocera also name a third variant, MQ66B. Flashing uses Qualcomm QFIL (maker's guide: https://mangmi.com/blogs/support-guides/mangmi-firmware-flashing-guide). Older packages are kept by a third party at https://archive.org/details/mangmi-air-x-firmware.

<a id="mangmi-air-x-pro"></a>
### MANGMI Air X Pro

`mangmi-air-x-pro`, Qualcomm Snapdragon 865 (SM8250)

- No original firmware found.
- Chip firmware for a Linux build: linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/): qcom/a650_gmu.bin, qcom/a650_sqe.fw, qcom/sm8250, qcom/vpu, ath11k/QCA6390/hw2.0, qca/htbtfw20.tlv and htnv20.bin; the rest from https://github.com/ROCKNIX/extra-firmware (folder SM8250), as used by ROCKNIX.
- Note: No original firmware found (searched: the maker's download page, web search). Launched in December 2026; not named in the ROCKNIX, Batocera or Armada lists.

<a id="mangmi-air-y"></a>
### MANGMI Air Y

`mangmi-air-y`, Qualcomm Snapdragon 662 (SM6115)

- Android: [1.1.24](https://drive.google.com/file/d/1XilBF-Qt1KjtPZ9qaDkcvaHc6-SH6WAx/view): full package, 2.9 GB, 2026-08-12, from the maker, link opens. [Page](https://mangmi.com/pages/download). Date is the build date in the file name.
- Chip firmware for a Linux build: linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/): qcom/qrb4210 (audio DSP), qcom/a630_sqe.fw, qcom/venus-6.0/venus.mbn; the device-specific rest (a610_zap.mbn, cdsp.mbn, modem.mbn, Wi-Fi, audio amplifier and touch files) from https://github.com/ROCKNIX/extra-firmware (folder SM6115), as used by ROCKNIX.
- Note: ROCKNIX names the device in its release 20261202, but its wiki has no page for it.

<a id="mangmi-air-y-pro"></a>
### MANGMI Air Y Pro

`mangmi-air-y-pro`, Qualcomm Snapdragon 865 (SM8250)

- Android: [1.0.62](https://drive.google.com/file/d/18hLXf0oNT49b091v5s8KEI8RABNMwivd/view): full package, 2.9 GB, 2026-08-08, from the maker, link opens. [Page](https://mangmi.com/pages/download). Date is the build date in the file name.
- Chip firmware for a Linux build: linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/): qcom/a650_gmu.bin, qcom/a650_sqe.fw, qcom/sm8250, qcom/vpu, ath11k/QCA6390/hw2.0, qca/htbtfw20.tlv and htnv20.bin; the rest from https://github.com/ROCKNIX/extra-firmware (folder SM8250), as used by ROCKNIX.
- Note: ROCKNIX names the device in its release 20261202, but its wiki has no page for it. Armada lists only the 8 GB model as supported.

<a id="mangmi-pocket-max"></a>
### MANGMI Pocket Max

`mangmi-pocket-max`, Qualcomm Snapdragon 865 (SM8250)

- Android: 1.0.73: only over the air or announced, no file found, 2.47 GB, 2026-12-22 (announced), third party. [Page](https://droix.net/knowledge-base/article/how-to-update-the-mangmi-pocket-max-firmware/). Offered over the air on the device; the page describes updating from 1.0.39. The date is that of a news article about the update (https://retrohandhelds.gg/mangmi-pocket-max-update-adds-virtual-memory-and-fixes-controller-issues/), not of the build.
- Android: [1.0.39](https://drive.google.com/file/d/1cmt5z5zw-YYzrQ5SMXXA7ehNGgHYRdzU/view): full package, 2.8 GB, 2026-03-16, from the maker, link opens. [Page](https://mangmi.com/pages/download). Newest full package; the date is the build date in the file name.
- Chip firmware for a Linux build: linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/): qcom/a650_gmu.bin, qcom/a650_sqe.fw, qcom/sm8250, qcom/vpu, ath11k/QCA6390/hw2.0, qca/htbtfw20.tlv and htnv20.bin; the rest from https://github.com/ROCKNIX/extra-firmware (folder SM8250), as used by ROCKNIX.
- Note: The newest version exists only over the air; the newest full package is 1.0.39. ROCKNIX names the device in its release 20261202, but its wiki has no page for it.

<a id="miyoo-a30"></a>
### Miyoo A30

`miyoo-a30`, Allwinner A33 (inferred)

- Linux: [20240713](https://drive.google.com/file/d/13xynSPzmfukWPcI-GCpm0Zepd9-NH1Bn/view): update only, 28 MB, 2024-07-13 (file date), from the maker, link opens. [Page](https://lomiyoo.com/pages/firmware). The date is read from the version name.
- Linux: 20240713: update only, 14 MB, 2024-07-21 (file date), third party. [Page](https://archive.org/details/miyoo282_fw_20240713). Third-party copy, seen in archive.org's file list.
- Linux: stock card content: type not stated, 2024-12-25 (file date), third party. [Page](https://github.com/spruceUI/Miyoo-A30-StockCard). Copy of the SD card content kept by the spruce project.
- Note: Model number miyoo282. The chip name is inferred, not read on the maker's page. The spruce project also offers a repair image (release UnbrickerImage).

<a id="miyoo-flip"></a>
### Miyoo Flip / Flip V2

`miyoo-flip`, Rockchip RK3566

- Linux: [202509](https://drive.google.com/file/d/132HbmE9MvwDZDCYb3dWBZkrzAdN0o4U1/view): update only, 58 MB, 2025-09-01 (file date), from the maker, link not checked. [Page](https://lomiyoo.com/pages/firmware). The version name gives only year and month.
- Linux: [250527](https://drive.google.com/file/d/1EioZzGVzWizapUWZNJIZOrnI_zTmwEQd/view): update only, 70 MB, 2025-05-27 (file date), from the maker, link not checked. [Page](https://lomiyoo.com/pages/firmware).
- Linux: [force flashing](https://drive.google.com/file/d/1RX7_Ux_qxFlmbEuV-VUOsNiAeGMwXtHY/view): full package, 116 MB, from the maker, link not checked. [Page](https://lomiyoo.com/pages/firmware). For flashing by cable; the version inside is not stated.
- Linux: [Flip V2, unable to boot](https://drive.google.com/file/d/1cNrrl5JukrP6R6Ktk1DagIR4As9u3--C/view): type not stated, 62 MB, from the maker, link not checked. [Page](https://lomiyoo.com/pages/firmware). Repair file for a Flip V2 that does not start.
- Linux: [system package](https://lomiyoo.com/pages/firmware): full package, from the maker, link not checked. Complete SD card content without games ("system package"); version and size are not shown. This card image may include games: only the page that links it is named.
- Linux: [20250228](https://github.com/spruceUI/spruceOS/releases/download/flip0.0/miyoo355_fw_20250228.zip): update only, 83 MB, 2025-03-30 (file date), third party, link not checked. [Page](https://github.com/spruceUI/spruceOS/releases/tag/flip0.0). Copy of Miyoo's update, kept by the spruce project.
- Chip firmware for a Linux build: ROCKNIX's RK3566 build uses boot files from https://github.com/rockchip-linux/rkbin and the general linux-firmware.git; the RTL8733BU Wi-Fi/Bluetooth chip needs an extra driver and firmware, see https://github.com/Zetarancio/zlyme (folder package/drivers). Miyoo also publishes an SDK on its firmware page.
- Note: Model number miyoo355. V2 (March 2025) has a better hinge. ROCKNIX does not list this device. A Flip V3 was reported by the press in October 2026 but no release was seen.

<a id="miyoo-mini-flip"></a>
### Miyoo Mini Flip

`miyoo-mini-flip`, SigmaStar SSD202D

- Linux: [261130](https://drive.google.com/file/d/1hGzH4eV8K6vbDMCm2O4XTf2ZICrSBJvE/view): update only, 15 MB, 2026-11-30 (file date), from the maker, link not checked. [Page](https://lomiyoo.com/pages/firmware). Firmware file for the internal memory. The date is read from the version name.
- Linux: [20251001](https://drive.google.com/file/d/1SbmP10HUD9IWNGCuup1emXmAAakP0iaF/view): update only, 28 MB, 2025-10-01 (file date), from the maker, link not checked. [Page](https://lomiyoo.com/pages/firmware). Matches build 202510011046. The date is read from the version name.
- Linux: [system package](https://lomiyoo.com/pages/firmware): full package, from the maker, link not checked. Complete SD card content without games ("system package"); version and size are not shown. This card image may include games: only the page that links it is named.
- Linux: [202510011046](https://github.com/spruceUI/sprigUI/releases/download/Official_Miyoo_Firmware/miyoo285_fw.img): update only, 16 MB, 2025-10-16 (file date), third party, link not checked. [Page](https://github.com/spruceUI/sprigUI/releases/tag/Official_Miyoo_Firmware). Copy kept by the sprigUI project.
- Note: Model number miyoo285. Third-party guides still call 202510011046 the newest version; Miyoo's page already offers 261130.

<a id="miyoo-mini-plus"></a>
### Miyoo Mini Plus

`miyoo-mini-plus`, SigmaStar SSD202D

- Linux: [0628 (202306282128)](https://drive.google.com/file/d/1GNSwiPOWEl2cLq2ZlK0jqDYIf5HMF0Mj/view): update only, 29 MB, 2023-06-28 (file date), from the maker, link not checked. [Page](https://lomiyoo.com/pages/firmware). The full build number comes from Onion's documentation.
- Linux: [system package](https://lomiyoo.com/pages/firmware): full package, from the maker, link not checked. Complete SD card content without games ("system package"); version and size are not shown. This card image may include games: only the page that links it is named.
- Note: Model number miyoo354. A copy linked by Onion's documentation answers 404.

<a id="miyoo-mini-plus-v2"></a>
### Miyoo Mini Plus V2

`miyoo-mini-plus-v2`, Rockchip RK3562

- No original firmware found.
- Note: No original firmware found (searched: Miyoo's firmware page, GitHub, web). On sale since October 2026 according to press reports, which also name the chip. No custom firmware found; files for the first Mini Plus are for another chip.

<a id="miyoo-mini"></a>
### Miyoo Mini V1, V2, V3

`miyoo-mini`, SigmaStar SSD202D

- Linux: 202306111426: type not stated, 2023-06-11 (file date), third party. [Page](https://onionui.github.io/docs/installation). Named by Onion's documentation as a known good version; no download was found.
- Linux: [20220419 (202204190828)](https://drive.google.com/file/d/1KCTnWBxtd65NsKh54qRz9akHLfGnT1E8/view): type not stated, 472 MB, 2022-04-24 (file date), third party, link opens. [Page](https://drive.google.com/drive/folders/1VtfcBCoIcpMIBY2FIyAtjV-Dg02JUvhG). Folder linked by Onion's documentation; the content of the archive was not checked.
- Note: Model number miyoo283. Miyoo's present firmware page no longer lists V1 to V3, and the old address miyooofficial.com is now an unrelated parked domain. Onion's documentation warns against versions 20221216 and 20221224.

<a id="miyoo-mini-v4"></a>
### Miyoo Mini V4

`miyoo-mini-v4`, SigmaStar SSD202D

- Linux: [1027 (202310271401)](https://drive.google.com/file/d/1ibbkcYfxOPA9D1MqRLRMUiqVFXIRxvI0/view): type not stated, 158 MB, 2023-10-27 (file date), from the maker, link not checked. [Page](https://lomiyoo.com/pages/firmware). For V4 only. The full build number comes from Onion's documentation.
- Linux: [0806](https://app.sugarsync.com/iris/wf/D4978471_09235444_7106755): type not stated, from the maker, link not checked. [Page](https://lomiyoo.com/pages/firmware). Listed by the maker as "Firmware 0806"; the year is not shown.
- Linux: [system package](https://lomiyoo.com/pages/firmware): full package, from the maker, link not checked. Complete SD card content without games ("system package"); version and size are not shown. This card image may include games: only the page that links it is named.
- Note: Screen of 752x560. Do not use files for V1 to V3.

<a id="miyoo-bittboy"></a>
### New BittBoy (V1 to V3.5)

`miyoo-bittboy`, Allwinner F1C100s / F1C500s

- Linux: [MIYOO_V20_6](https://drive.google.com/file/d/1nsqBDYkV2WJldPlWwMVr_ZDYGWhXooqf/view): type not stated, 8.4 MB, 2020-03-10 (file date), third party, link opens. [Page](https://drive.google.com/drive/folders/1PAYQC8loV2114ips-0wjMxzbXa4VdLp5). Memory dump collected by the MiyooCFW project.
- Linux: [stock V2](https://drive.google.com/file/d/1d_HOcSpaksg8QfYX4H0Hp9BRu_F_c1eb/view): full package, 4.3 MB, 2020-03-10 (file date), third party, link opens. [Page](https://drive.google.com/drive/folders/1PAYQC8loV2114ips-0wjMxzbXa4VdLp5). Memory dump collected by the MiyooCFW project.
- Linux: [stock V1](https://drive.google.com/file/d/1JASJpnpuwz5YOT6UeI5cMihe7oQwEXya/view): full package, 4.3 MB, 2020-03-10 (file date), third party, link opens. [Page](https://drive.google.com/drive/folders/1PAYQC8loV2114ips-0wjMxzbXa4VdLp5). Memory dump collected by the MiyooCFW project.
- Note: Versions 2.5 and later have no original firmware inside and start only from the SD card. No firmware from the maker was found; bittboy.com answers with an empty page.

<a id="nintendo-switch"></a>
### Nintendo Switch (v1, v2, Lite, OLED)

`nintendo-switch`, NVIDIA Tegra X1

- No original firmware found.
- Note: Listed only as a target for LineageOS and Linux; Nintendo's firmware is deliberately not linked. LineageOS 22.2 comes in two builds: nx (Android TV) and nx_tab (tablet).

<a id="powkiddy-a9"></a>
### Powkiddy A9

`powkiddy-a9`, not confirmed

- Linux: version not stated: type not stated, 777 MB, 2023-10-01 (file date), third party. [Page](https://archive.org/details/aiwo-g1000-powkiddya12-a13). Backup of the original system mixed with early custom firmware; date of upload.
- Note: Also sold as Ragebee 7. No package from the maker found. The operating system was not confirmed. No custom firmware project found.

<a id="powkiddy-a13"></a>
### Powkiddy A13 / A12

`powkiddy-a13`, Rockchip RK3128

- Linux: version not stated: type not stated, 4302 MB, 2023-10-01 (file date), third party. [Page](https://archive.org/details/aiwo-g1000-powkiddya12-a13). Backup of the original system mixed with early custom firmware; date of upload.
- Note: No package from the maker found.

<a id="powkiddy-q90"></a>
### Powkiddy Q90 / V90 / Q20

`powkiddy-q90`, Allwinner F1C100s family (not confirmed)

- Linux: version not stated: full package, 607 MB, 2024-05-03 (file date), third party. [Page](https://archive.org/details/q-90-stock-firmware). Uploaded as Q90 stock firmware, said to fit the V90; date of upload, contents not checked.
- Note: No package from the maker found. V90, Q90 and Q20 are separate models that share MiyooCFW.

<a id="powkiddy-rgb10"></a>
### Powkiddy RGB10

`powkiddy-rgb10`, Rockchip RK3326

- No original firmware found.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin); Wi-Fi firmware for ESP8089 modules from https://github.com/armbian/firmware, other Wi-Fi chips from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), as used in the ROCKNIX RK3326 sources.
- Note: No original firmware found (searched: the maker's news pages, archive.org, web search). The ArkOS wiki uses the same image for RGB10S, V10 and RGB20.

<a id="powkiddy-rgb10-max"></a>
### Powkiddy RGB10 Max

`powkiddy-rgb10-max`, Rockchip RK3326

- No original firmware found.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin); Wi-Fi firmware for ESP8089 modules from https://github.com/armbian/firmware, other Wi-Fi chips from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), as used in the ROCKNIX RK3326 sources.
- Note: No original firmware found (searched: the maker's news pages, archive.org, web search). The RGB10 Max 2 is a separate model for which nothing was found.

<a id="powkiddy-rgb10-max-3"></a>
### Powkiddy RGB10 Max 3

`powkiddy-rgb10-max-3`, Rockchip RK3566

- No original firmware found.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin); Wi-Fi firmware from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), as used in the ROCKNIX RK3566 sources.
- Note: No original firmware found (searched: the maker's news pages, archive.org, web search). Not the same device as the RGB10 Max 3 Pro, which has another chip.

<a id="powkiddy-rgb10-max-3-pro"></a>
### Powkiddy RGB10 Max 3 Pro

`powkiddy-rgb10-max-3-pro`, Amlogic A311D

- No original firmware found.
- Chip firmware for a Linux build: Boot files come from https://github.com/LibreELEC/amlogic-boot-fip, as used in the ROCKNIX S922X sources, which list no extra firmware package for this chip.
- Note: No original firmware found (searched: the maker's news pages, archive.org, web search). ROCKNIX and UnofficialOS use their S922X image.

<a id="powkiddy-rgb10x"></a>
### Powkiddy RGB10X

`powkiddy-rgb10x`, Rockchip RK3326

- No original firmware found.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin); Wi-Fi firmware for ESP8089 modules from https://github.com/armbian/firmware, other Wi-Fi chips from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), as used in the ROCKNIX RK3326 sources.
- Note: No original firmware found (searched: the maker's news pages, archive.org, web search). ArkOS uses the image of the Anbernic RG351MP.

<a id="powkiddy-rgb20-pro"></a>
### Powkiddy RGB20 Pro

`powkiddy-rgb20-pro`, Rockchip RK3566

- No original firmware found.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin); Wi-Fi firmware from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), as used in the ROCKNIX RK3566 sources.
- Note: No original firmware found (searched: the maker's news pages, archive.org, web search).

<a id="powkiddy-rgb20s"></a>
### Powkiddy RGB20S

`powkiddy-rgb20s`, Rockchip RK3326

- Linux: version not stated: full package, 13255 MB, 2025-06-23 (file date), third party. [Page](https://archive.org/details/pow-kiddy-rgb-20-s-tf-1-os). Copy of the system card made by a user; date of upload. Whether games are included was not checked, so no direct link is given.
- Linux: ArkOS (English): full package, 14910 MB, 2024-11-11 (file date), third party. [Page](https://archive.org/details/ark-os-rg-20-s-en). Uploaded as stock firmware; date of upload. Whether games are included was not checked, so no direct link is given.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin); Wi-Fi firmware for ESP8089 modules from https://github.com/armbian/firmware, other Wi-Fi chips from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), as used in the ROCKNIX RK3326 sources.
- Note: No package from the maker found, only third-party card copies. ROCKNIX names the device in release 20261202, but its wiki has no page for it.

<a id="powkiddy-rgb20sx"></a>
### Powkiddy RGB20SX

`powkiddy-rgb20sx`, Rockchip RK3566

- No original firmware found.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin); Wi-Fi firmware from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), as used in the ROCKNIX RK3566 sources.
- Note: No original firmware found (searched: the maker's news pages, archive.org, web search).

<a id="powkiddy-rgb30"></a>
### Powkiddy RGB30

`powkiddy-rgb30`, Rockchip RK3566

- No original firmware found.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin); Wi-Fi firmware from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), as used in the ROCKNIX RK3566 sources.
- Note: No original firmware found (searched: the maker's news pages, archive.org, web search). Two hardware revisions exist.

<a id="powkiddy-rk2023"></a>
### Powkiddy RK2023

`powkiddy-rk2023`, Rockchip RK3566

- Linux: [ArkOS image](https://1drv.ms/u/s!AuTit4vDCXFOsVCAaNa91bzP_l7G?e=mfXtQX): full package, from the maker, link refused our check. [Page](https://powkiddy.com/blogs/news/arkos-image-has-been-released-for-powkiddy-rk2023). Community system ArkOS, announced by the maker. The Google Drive link on the page is dead; the OneDrive link could not be read by an automated check.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin); Wi-Fi firmware from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), as used in the ROCKNIX RK3566 sources.
- Note: No firmware of the maker's own found, only its announcement of an ArkOS image.

<a id="powkiddy-v20"></a>
### Powkiddy V20

`powkiddy-v20`, Allwinner A133

- No original firmware found.
- Note: No original firmware found (searched: the maker's news pages, archive.org, web search). It ships with a system based on Batocera.

<a id="powkiddy-v90s"></a>
### Powkiddy V90S

`powkiddy-v90s`, Allwinner A133P

- Linux: [version not stated](https://github.com/game-de-it/testrepo/releases/tag/V90S_stockOS): full package, 4430 MB (3 parts), 2025-05-30 (file date), third party, link opens. Copy of the original system, which is based on Batocera; date of upload. Not shown to be free of games or personal data: only the listing page is linked.
- Note: No package from the maker found, only a third-party copy.

<a id="powkiddy-x2"></a>
### Powkiddy X2

`powkiddy-x2`, not confirmed

- Linux: version not stated: type not stated, 1114 MB, 2023-10-01 (file date), third party. [Page](https://archive.org/details/aiwo-g1000-powkiddya12-a13). Backup of the original system mixed with early custom firmware; date of upload.
- Note: No package from the maker found. The operating system was not confirmed. No custom firmware project found.

<a id="powkiddy-x15"></a>
### Powkiddy X15

`powkiddy-x15`, not confirmed

- Android: version not stated: full package, 3189 MB, 2023-08-31 (file date), third party. [Page](https://archive.org/details/powkiddy-x-15-X-18-backup.-7z). Backup of an original device made by a user; date of upload.
- Note: No package from the maker found, only a user's backup.

<a id="powkiddy-x18"></a>
### Powkiddy X18

`powkiddy-x18`, not confirmed

- Android: version not stated: full package, 3215 MB, 2023-08-31 (file date), third party. [Page](https://archive.org/details/powkiddy-x-15-X-18-backup.-7z). Backup of an original device made by a user; date of upload.
- Note: No package from the maker found, only a user's backup. Not the same device as the X18S.

<a id="powkiddy-x18s"></a>
### Powkiddy X18S

`powkiddy-x18s`, Unisoc T618 (inferred)

- Android: [vVI130007 (GMS)](https://drive.google.com/file/d/1QwAvF9744hQXxFCmZCzktCGb-9i1UfPA/view): full package, 1.6 GB, 2022-01-18 (file date), from the maker, link opens. [Page](https://powkiddy.com/blogs/news/x18s-latest-gms-firmware-please-download-and-use). For the white version.
- Android: [version not stated](https://drive.google.com/file/d/1ihV7kAGxp9MsFTZgTjzpMdKCZHGIX6dK/view): type not stated, 1.3 GB, 2022-01-01 (file date), from the maker, link opens. [Page](https://powkiddy.com/blogs/news/x18s-latest-gms-firmware-please-download-and-use). update.zip for updating from an SD card; its size suggests a complete system, but the version is not stated.
- Android: [version not stated](https://drive.google.com/drive/folders/1GohEOIBbgjWucWNrSN0VRaBwrXG0Gh8b): type not stated, from the maker, link **dead**. [Page](https://powkiddy.com/blogs/news/x18s-black-firmware). Separate firmware for the black version.
- Note: The black and white versions need different firmware; the link for the black version is dead. The chip is from general knowledge, not from the maker's page. No custom firmware found.

<a id="powkiddy-x28"></a>
### Powkiddy X28

`powkiddy-x28`, Unisoc T618 (inferred)

- Android: [June 11](https://1drv.ms/f/s!AuTit4vDCXFOtEnO4hay-DXEpfGh?e=ItpRwN): type not stated, from the maker, link refused our check. [Page](https://powkiddy.com/blogs/news/x28-latest-firmware-june-11). The page names June 11 without a year. The OneDrive folder could not be read by an automated check, and visitors write that the files are gone.
- Android: [original](https://1drv.ms/f/s!AuTit4vDCXFOszEZjqH5SMiO4jq-?e=F7kkVV): type not stated, from the maker, link refused our check. [Page](https://powkiddy.com/blogs/news/powkiddy-x28-original-firmware). The OneDrive folder could not be read by an automated check, and visitors write that the files are gone.
- Note: Whether the maker's files still exist is open. GammaOS Next lists the device only as planned. The chip is from general knowledge.

<a id="powkiddy-x35h"></a>
### Powkiddy X35H

`powkiddy-x35h`, Rockchip RK3566

- No original firmware found.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin); Wi-Fi firmware from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), as used in the ROCKNIX RK3566 sources.
- Note: No original firmware found (searched: the maker's news pages, archive.org, web search). ROCKNIX has a wiki page for it, but the device list of release 20261202 does not name it.

<a id="powkiddy-x35s"></a>
### Powkiddy X35S

`powkiddy-x35s`, Rockchip RK3566

- No original firmware found.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin); Wi-Fi firmware from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), as used in the ROCKNIX RK3566 sources.
- Note: No original firmware found (searched: the maker's news pages, archive.org, web search).

<a id="powkiddy-x51"></a>
### Powkiddy X51

`powkiddy-x51`, Actions ATM7051 family (not confirmed)

- Linux: version not stated: type not stated, 60 MB, 2023-10-24 (file date), third party. [Page](https://archive.org/details/571a9b8ea5e026f85bdf5bd2fc16056329e124a7). Firmware update archive; partition copies of a device stand beside it. Date of upload.
- Note: No package from the maker found, only a third-party copy.

<a id="powkiddy-x55"></a>
### Powkiddy X55

`powkiddy-x55`, Rockchip RK3566

- Linux: [JELOS 20240313](https://archive.org/download/jelos-x55/JELOS-RK3566-X55.aarch64-20240313.img.gz): full package, 1099 MB, 2024-03-13, third party, link opens. [Page](https://archive.org/details/jelos-x55). The device was sold with JELOS, a community system. This is a later JELOS build, not necessarily the one it shipped with. Date from the file name.
- Chip firmware for a Linux build: Boot blobs come from Rockchip's rkbin (https://github.com/rockchip-linux/rkbin); Wi-Fi firmware from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), as used in the ROCKNIX RK3566 sources.
- Note: No package from the maker found; JELOS itself has ended.

<a id="powkiddy-x70"></a>
### Powkiddy X70

`powkiddy-x70`, Actions ATM7051

- Linux: 2.0 (230822): full package, 83 MB, 2023-08-22, third party. [Page](https://archive.org/details/atm-7051-game-hdmi-ddr-128-1024600-032-x-70-032-v-1-khxr-v-2.0-230822-1). Date from the file name.
- Note: No package from the maker found, only a third-party copy. The same custom firmware covers X39 Pro and X45, for which no original firmware was found.

<a id="razer-edge"></a>
### Razer Edge

`razer-edge`, Qualcomm Snapdragon G3x Gen 1 (inferred)

- Android: RazerEdge5G-12-user-155: only over the air or announced, no file found, 2025-01-08, third party. [Page](https://www.verizon.com/support/razer-edge-5g-update/). Only for the 5G model, published by the mobile network Verizon (System Update 8).
- Note: No factory image found (searched: the maker's forum and support pages, web search); the newest version for the Wi-Fi model was not found. LineageOS has separate guides for the 5G and Wi-Fi models and needs Android 12 of the original system first. The chip is from general knowledge.

<a id="retroid-pocket-2"></a>
### Retroid Pocket 2

`retroid-pocket-2`, MediaTek MT6580A

- Android: [Android 8.1 (no version given)](https://wiki.retroidhandhelds.com/index.php?title=Firmware): type not stated, from the maker, link **dead**. [Page](https://www.goretroid.com/pages/software). Retroid's software page points to this wiki page for the 8.1 upgrade; it answers "not found" (404).
- Android: [no version given](https://droix.net/knowledge-base/kb-dl/retroid-pocket-2-stock-firmware/Unversioned/): full package, 2023-06-07 (file date), third party, link not checked. [Page](https://droix.net/knowledge-base/device/retroid-pocket-2/). Dealer copy (DROIX), hosted elsewhere; the file behind the link was not checked.
- Note: Retroid's software page also links a small instruction file about black screen and joystick drift (alive); it says no update is needed from software number 20210223 on.

<a id="retroid-pocket-2-plus"></a>
### Retroid Pocket 2+

`retroid-pocket-2-plus`, Unisoc Tiger T310

- Android: [no version given](https://droix.net/knowledge-base/kb-dl/retroid-pocket-2-plus-stock-firmware/Unversioned/): full package, 2023-07-10 (file date), third party, link not checked. [Page](https://droix.net/knowledge-base/device/retroid-pocket-2-plus/). Dealer copy (DROIX), hosted elsewhere; the file behind the link was not checked.
- Note: Retroid's own software page (goretroid.com/pages/software) offers files for the Pocket 2 only; the stock system exists as Android 9 and Android 11.

<a id="retroid-pocket-2s"></a>
### Retroid Pocket 2S

`retroid-pocket-2s`, Unisoc Tiger T610

- No original firmware found.
- Note: No original firmware found (searched: Retroid software page, TheGammaSqueeze collection, DROIX, GitHub, web search). No custom firmware found either.

<a id="retroid-pocket-3"></a>
### Retroid Pocket 3

`retroid-pocket-3`, Unisoc Tiger T310

- No original firmware found.
- Note: No original firmware found (searched: Retroid software page, TheGammaSqueeze collection, DROIX, GitHub, web search). The GitHub project hartleyshc/retroid-pac promises packages for the 3 and 3+ but contains only a readme file.

<a id="retroid-pocket-3-plus"></a>
### Retroid Pocket 3+

`retroid-pocket-3-plus`, Unisoc Tiger T618

- Android: 1.0.0.86: only over the air or announced, no file found, 2024-07-25 (announced), from the maker. [Page](https://whirlchain.com/retroid-pocket-3-firmware-update-ota-updates/). From an owner's report of that date; newer versions may exist.
- Note: No downloadable original firmware found. Owners write of a self-made rescue package (.pac) that circulated on Discord and was later removed; it is not from Retroid.

<a id="retroid-pocket-4"></a>
### Retroid Pocket 4

`retroid-pocket-4`, MediaTek Dimensity 900

- No original firmware found.
- Note: No original firmware found (searched: Retroid software page, TheGammaSqueeze collection, DROIX, GitHub, web search). The packages for the 4 Pro are for another chip.

<a id="retroid-pocket-4-pro"></a>
### Retroid Pocket 4 Pro

`retroid-pocket-4-pro`, MediaTek Dimensity 1100

- Android: 1.0.0.167: only over the air or announced, no file found, from the maker. [Page](https://www.notebookcheck.net/Update-fixes-Retroid-Pocket-4-Pro-s-compatibility-issue-with-the-Retroid-Dual-Screen-Add-on.1104363.0.html). Over-the-air update from 2025, reported by Notebookcheck.
- Android: [2024-06-28](https://drive.google.com/file/d/1ZuMW-1Jkb9MIDcJBuXovUzQYbIBN0ZA-): full package, 5.2 GB, 2024-06-28 (file date), third party, link opens. [Page](https://github.com/TheGammaSqueeze/GammaOSNext/issues/32). RP4Pro_2024-06-28.7z in the Drive folder "RP4 Pro Firmware Package" (https://drive.google.com/drive/folders/1a3IEytHEBHXsptg0ZW3Ry6A2YOisiAke) with flash tool and guide. The GammaOS developer says it comes from Retroid; Retroid's own page does not link it.
- Note: The full package is older than the newest over-the-air version.

<a id="retroid-pocket-5"></a>
### Retroid Pocket 5

`retroid-pocket-5`, Qualcomm Snapdragon 865 (SM8250)

- No original firmware found.
- Chip firmware for a Linux build: linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/sm8250/ (adsp, cdsp, a650_zap; the sensor core file slpi comes from qcom/sm8250/Thundercomm/RB5/) plus ath11k/QCA6390.
- Note: Retroid's own software page (goretroid.com/pages/software) offers files for the Pocket 2 only; no version number of the current over-the-air firmware was found. A pre-release build marked not for retail units also circulates; it is not listed.

<a id="retroid-pocket-6"></a>
### Retroid Pocket 6

`retroid-pocket-6`, Qualcomm Snapdragon 8 Gen 2 (QCS8550)

- Android: 1.0.0.404: only over the air or announced, no file found, from the maker. [Page](https://www.notebookcheck.net/AYN-Odin-3-and-Retroid-Pocket-6-get-new-software-updates.1325775.0.html). First over-the-air update since launch, June 2026, reported by Notebookcheck.
- Chip firmware for a Linux build: ROCKNIX extra-firmware, https://github.com/ROCKNIX/extra-firmware, folder SM8550/qcom/sm8550/ayn/odin2/ (audio and compute processors) and SM8550/ath12k (Wi-Fi); graphics files from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/sm8550/a740_zap.mbn. linux-firmware.git has no folder for this maker under qcom/sm8550/. ROCKNIX uses the Odin 2 files for this device.
- Note: No downloadable original firmware found. ROCKNIX tells two versions apart (one with the D-pad on top).

<a id="retroid-pocket-classic"></a>
### Retroid Pocket Classic

`retroid-pocket-classic`, Qualcomm Snapdragon G1 Gen 2 (SM4450)

- Android: [1.0.0.44](https://github.com/TheGammaSqueeze/Retroid_Pocket_Stock_Firmware/releases/tag/Android14_RPClassic_V1.0.0.44_20250416_161317_user.7z): full package, 2.3 GB (2 parts), 2025-04-16 (file date), third party, link opens. [Page](https://github.com/TheGammaSqueeze/Retroid_Pocket_Stock_Firmware/releases). Raw dump of the firmware the unit shipped with, without a flashing package. The date is that of the build; Android 14.
- Chip firmware for a Linux build: ROCKNIX extra-firmware, https://github.com/ROCKNIX/extra-firmware, folder SM4450/qcom/sm4450/RPClassic/ and a613_zap.mbn; Wi-Fi from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), ath10k/WCN3990. linux-firmware.git has no qcom/sm4450/ folder.
- Note: GammaOS warns: units made in March 2026 or later must not be flashed with its release (boot loop). ROCKNIX and Batocera know a later revision "Rev Q".

<a id="retroid-pocket-classic-6"></a>
### Retroid Pocket Classic 6 (six-button version)

`retroid-pocket-classic-6`, Qualcomm Snapdragon G1 Gen 2 (SM4450)

- No original firmware found.
- Chip firmware for a Linux build: ROCKNIX extra-firmware, https://github.com/ROCKNIX/extra-firmware, folder SM4450/qcom/sm4450/RPClassic/ and a613_zap.mbn; Wi-Fi from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), ath10k/WCN3990. linux-firmware.git has no qcom/sm4450/ folder.
- Note: No original firmware found for the six-button version as such. The 1.0.0.44 dump of the Classic does not say which version it came from. ROCKNIX has separate files for it and for its Rev Q.

<a id="retroid-pocket-duo"></a>
### Retroid Pocket Duo

`retroid-pocket-duo`, Qualcomm Dragonwing Q-7790 (CQ7790S)

- No original firmware found.
- Chip firmware for a Linux build: linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/eliza/ (adsp, cdsp, gen71700_zap); Batocera carries a Retroid audio topology file in board/batocera/qualcomm/sm7750/fsoverlay/lib/firmware/qcom/eliza/.
- Note: No original firmware found (searched: Retroid software page, TheGammaSqueeze collection, DROIX, GitHub, web search). Batocera has source files for the device but no image on its download page. The ROCKNIX release of 2026-12-02 does not name it.

<a id="retroid-pocket-duo-lite"></a>
### Retroid Pocket Duo Lite

`retroid-pocket-duo-lite`, Qualcomm Dragonwing QCS6125 (SM6125)

- No original firmware found.
- Chip firmware for a Linux build: ROCKNIX extra-firmware, https://github.com/ROCKNIX/extra-firmware, folder SM6115/qcom/sm6125/ and SM6115/ath10k/WCN3990/hw1.0/retroid-duolite/. linux-firmware.git has no qcom/sm6125/ folder.
- Note: No original firmware found (searched: Retroid software page, TheGammaSqueeze collection, DROIX, GitHub, web search). Batocera has source files for the device but does not name it on its download page. GammaOS Next exists only as a private test version.

<a id="retroid-pocket-duo-lite-plus"></a>
### Retroid Pocket Duo Lite Plus

`retroid-pocket-duo-lite-plus`, Qualcomm Dragonwing Q-7790

- No original firmware found.
- Chip firmware for a Linux build: linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/eliza/ (adsp, cdsp, gen71700_zap); Batocera carries a Retroid audio topology file in board/batocera/qualcomm/sm7750/fsoverlay/lib/firmware/qcom/eliza/.
- Note: No original firmware found (searched: Retroid software page, TheGammaSqueeze collection, DROIX, GitHub, web search). Batocera has source files for the device but no image on its download page.

<a id="retroid-pocket-flip"></a>
### Retroid Pocket Flip

`retroid-pocket-flip`, Unisoc Tiger T618

- Android: [1.0.1.9](https://droix.net/knowledge-base/kb-dl/retroid-pocket-flip-stock-firmware/v1.0.1.9/): full package, 2 GB, 2026-10-16 (file date), third party, link not checked. [Page](https://droix.net/knowledge-base/device/retroid-pocket-flip/). Dealer copy (DROIX); the date is that of the upload there. The link first asks the visitor to accept a risk notice.
- Note: Retroid's own software page (goretroid.com/pages/software) offers files for the Pocket 2 only; no custom firmware found. DROIX also lists an entry "1.9" dated 2024-10-16, probably the same version.

<a id="retroid-pocket-flip-2"></a>
### Retroid Pocket Flip 2

`retroid-pocket-flip-2`, Qualcomm Snapdragon 865 (SM8250)

- Android: 1.0.0.311: only over the air or announced, no file found, from the maker. [Page](https://github.com/JestyLabs/Jesty-RP-Charging-Separation). Version named by an app developer as installed on a 12 GB unit; whether it is the newest is not known.
- Android: [1.0.0.117](https://github.com/TheGammaSqueeze/Retroid_Pocket_Stock_Firmware/releases/tag/Android13_RPFlip2_V1.0.0.117_20250329_081552_user): full package, 2.4 GB (4 parts), 2025-03-29 (file date), third party, link opens. [Page](https://github.com/TheGammaSqueeze/Retroid_Pocket_Stock_Firmware/releases). For the Qualcomm rescue mode (EDL), split into parts, with guide. The date is that of the build; Android 13.
- Chip firmware for a Linux build: linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/sm8250/ (adsp, cdsp, a650_zap; the sensor core file slpi comes from qcom/sm8250/Thundercomm/RB5/) plus ath11k/QCA6390.
- Note: Retroid's own software page (goretroid.com/pages/software) offers files for the Pocket 2 only; ROCKNIX tells two screen versions apart (one from Visionox); whether the package fits both is not stated.

<a id="retroid-pocket-flip-3"></a>
### Retroid Pocket Flip 3

`retroid-pocket-flip-3`, Qualcomm QCS8550 (Snapdragon 8 Gen 2 class)

- No original firmware found.
- Note: Pre-orders began 2026-12-28, delivery is announced for late January 2027. No original firmware and no custom firmware found yet.

<a id="retroid-pocket-g2"></a>
### Retroid Pocket G2

`retroid-pocket-g2`, Qualcomm Snapdragon G2 Gen 2

- Android: 1.0.0.176: only over the air or announced, no file found, from the maker. [Page](https://www.notebookcheck.net/Retroid-releases-OTA-update-for-discontinued-handheld.1257906.0.html). Over-the-air update of March 2026, reported by Notebookcheck.
- Note: No downloadable original firmware and no custom firmware found. Retroid has discontinued the model.

<a id="retroid-pocket-mini"></a>
### Retroid Pocket Mini

`retroid-pocket-mini`, Qualcomm Snapdragon 865 (SM8250)

- Android: [1.0.0.310](https://github.com/TheGammaSqueeze/Retroid_Pocket_Stock_Firmware/releases/tag/Android10_RPMini_V1.0.0.310_20240926_181623_user): full package, 2.7 GB (4 parts), 2024-09-26 (file date), third party, link opens. [Page](https://github.com/TheGammaSqueeze/Retroid_Pocket_Stock_Firmware/releases). For the Qualcomm rescue mode (EDL), split into parts, with guide. The date is that of the build; Android 10.
- Chip firmware for a Linux build: linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/sm8250/ (adsp, cdsp, a650_zap; the sensor core file slpi comes from qcom/sm8250/Thundercomm/RB5/) plus ath11k/QCA6390.
- Note: Retroid's own software page (goretroid.com/pages/software) offers files for the Pocket 2 only; the only package found is the early Android 10 build. The Mini V2 has a different screen and its own entry.

<a id="retroid-pocket-mini-v2"></a>
### Retroid Pocket Mini V2

`retroid-pocket-mini-v2`, Qualcomm Snapdragon 865 (SM8250)

- No original firmware found.
- Chip firmware for a Linux build: linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/sm8250/ (adsp, cdsp, a650_zap; the sensor core file slpi comes from qcom/sm8250/Thundercomm/RB5/) plus ath11k/QCA6390.
- Note: No original firmware found (searched: Retroid software page, TheGammaSqueeze collection, DROIX, GitHub, web search). The package for the first Mini is not stated to fit the V2.

<a id="retroid-pocket-nova"></a>
### Retroid Pocket Nova

`retroid-pocket-nova`, Qualcomm QCS8550 (Snapdragon 8 Gen 2 class)

- No original firmware found.
- Chip firmware for a Linux build: ROCKNIX extra-firmware, https://github.com/ROCKNIX/extra-firmware, folder SM8550/qcom/sm8550/ayn/odin2/ (audio and compute processors) and SM8550/ath12k (Wi-Fi); graphics files from linux-firmware.git (https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/), qcom/sm8550/a740_zap.mbn. linux-firmware.git has no folder for this maker under qcom/sm8550/. ROCKNIX uses the Odin 2 files for this device.
- Note: No original firmware found (searched: Retroid software page, TheGammaSqueeze collection, DROIX, GitHub, web search).

<a id="sjgam-m17"></a>
### SJGAM M17

`sjgam-m17`, Rockchip RK3126C

- No original firmware found.
- Note: No original firmware found (searched: web, GitHub, archive.org). Technical notes: https://github.com/pictonys/SJGAM-M17.

<a id="sjgam-m19"></a>
### SJGAM M19

`sjgam-m19`, Rockchip RK3566

- No original firmware found.
- Chip firmware for a Linux build: ROCKNIX's RK3566 build uses boot files from https://github.com/rockchip-linux/rkbin and the general linux-firmware.git.
- Note: No original firmware found (searched: web, GitHub). Also sold as Xiaobawang Q9. The original system is EmuELEC 4.3 and locked; the port replaces the start program in the internal memory.

<a id="sjgam-m21"></a>
### SJGAM M21

`sjgam-m21`, N909 (name given in a review)

- No original firmware found.
- Note: No original firmware found (searched: web, GitHub, archive.org). Reports disagree on the original system: EmuELEC 4.3 or a locked EmuELEC 3.9. The last MyMinUI release with an M21 file is 20260208.

<a id="sjgam-m22-pro"></a>
### SJGAM M22 / M22 Pro

`sjgam-m22-pro`, None

- No original firmware found.
- Note: No original firmware found (searched: web, GitHub, archive.org). MyMinUI names only the M22 Pro; its last release with a file for it is 20260208 and its author has stopped support.

<a id="sjgam-m27"></a>
### SJGAM M27

`sjgam-m27`, Rockchip RK3188

- Android: [original dump, board R10 V2.3 (Android 4.4)](https://github.com/wisittheunknow-sys/Sjgam-m27-Unlock): full package, 331 MB, 2026-12-25 (file date), third party, link opens. For the revision with internal memory. Not shown to be free of games or personal data: only the listing page is linked.
- Android: [stock recovery 1.0 (Android 4.4)](https://github.com/mmgroub/SJGAM-M27-RK3188-Recovery/releases/download/v1.0/SJGAM-M27-RK3188-Recovery.rar): full package, 551 MB, 2026-12-15, third party, link opens. [Page](https://github.com/mmgroub/SJGAM-M27-RK3188-Recovery). For the revision without internal memory.
- Note: Sold as "RK3568B2", but the chip is an RK3188. Two board revisions need different files.

<a id="trimui-brick"></a>
### TrimUI Brick / Brick Hammer

`trimui-brick`, Allwinner A133P

- Linux: [1.1.1 (20251126)](https://github.com/trimui/firmware_brick/releases/download/v1.1.1-20251126/sd_recovery_BRICK_tg3040_v1.1.1_20251126.zip): full package, 2.02 GB, 2025-12-01, from the maker, link opens. [Page](https://trimui.com/pages/trimui-brick-firmware). SD card recovery image.
- Linux: [1.1.1 (20251126)](https://github.com/trimui/firmware_brick/releases/download/v1.1.1-20251126/TG3040_Brick_firmware_v1.1.1.zip): update only, 118 MB, 2025-12-01, from the maker, link opens. [Page](https://trimui.com/pages/trimui-brick-firmware). Update file for a working device.
- Chip firmware for a Linux build: No complete public list of chip firmware found; TrimUI publishes an SDK at https://github.com/trimui/toolchain_sdk_smartpro and Knulli publishes GPU drivers at https://github.com/knulli-cfw/ge8300-drivers.
- Note: Model number TG3040. The Brick Hammer uses the same firmware page. TrimUI's own system is Linux; GammaOS Nano boots Android from the SD card. CrossMix-OS does not support the Brick.

<a id="trimui-brick-hammer-pro-u"></a>
### TrimUI Brick Hammer Pro U

`trimui-brick-hammer-pro-u`, Qualcomm Snapdragon G2 Gen 1 (SM6450)

- Android: [20261207.105831 (Android 15)](https://github.com/trimui/ota/releases/download/tg4070/trimui_tg4070_full_20261207.105831.zip): full package, 1.75 GB, 2026-12-07 (file date), from the maker, link opens. [Page](https://github.com/trimui/ota/releases/tag/tg4070). Complete over-the-air package from the maker's update channel. No recovery or cable-flash image was seen. The date is the build number; the file was uploaded 2026-12-10.
- Android: 20261207.105831 (Android 15): update from 20261205.110519, 455 KB, 2026-12-07 (file date), from the maker. [Page](https://github.com/trimui/ota/releases/tag/tg4070). Step update in the same release.
- Android: 20261207.105831 (Android 15): update from 20261125.155812, 1.6 MB, 2026-12-07 (file date), from the maker. [Page](https://github.com/trimui/ota/releases/tag/tg4070). Step update in the same release.
- Android: 20261207.105831 (Android 15): update from 20261119.105607, 1.6 MB, 2026-12-07 (file date), from the maker. [Page](https://github.com/trimui/ota/releases/tag/tg4070). Step update in the same release.
- Chip firmware for a Linux build: https://github.com/ROCKNIX/extra-firmware, folder SM6450 (qcom/sm6450/TG4070 for the DSPs, GPU zap file and Wi-Fi, plus GPU, audio and Bluetooth files), together with ath10k/WCN3990/hw1.0 from linux-firmware.git.
- Note: Model number TG4070; TrimUI also calls it Brick Pro U. ROCKNIX's sources contain a device file for it, but ROCKNIX's device list does not name it.

<a id="trimui-brick-pro"></a>
### TrimUI Brick Pro

`trimui-brick-pro`, Allwinner A133P

- Linux: [1.1.1 (20260717)](https://github.com/trimui/firmware_brickpro/releases/download/v1.1.1-20260717/sd_recovery_tg4040_brick_pro_v1.1.1_20260717.7z): full package, 154 MB, 2026-07-18, from the maker, link opens. [Page](https://github.com/trimui/firmware_brickpro/releases/tag/v1.1.1-20260717). SD card recovery image.
- Linux: [1.1.1 (20260717)](https://github.com/trimui/firmware_brickpro/releases/download/v1.1.1-20260717/trimui_tg4040_20260717_v1.1.1.7z): update only, 133 MB, 2026-07-18, from the maker, link opens. [Page](https://github.com/trimui/firmware_brickpro/releases/tag/v1.1.1-20260717). Update file for a working device.
- Chip firmware for a Linux build: No complete public list of chip firmware found; TrimUI publishes an SDK at https://github.com/trimui/toolchain_sdk_smartpro and Knulli publishes GPU drivers at https://github.com/knulli-cfw/ge8300-drivers.
- Note: Model number TG4040.

<a id="trimui-model-s"></a>
### TrimUI Model S

`trimui-model-s`, Allwinner F1C200S (inferred)

- Linux: [0.108](http://www.trimui.com/download/Trimui_Factory_Recovery_model_S_dark_V0.108.7z): full package, from the maker, link **dead**. [Page](https://trimui.com/pages/trimui-model-s-firmware). The maker's page names this factory recovery file without a link; the old direct address answers 404.
- Note: Also sold as PowKiddy A66. No working download of the original firmware was found. plumOS needs firmware 0.108; MinUI Legacy does not work with 0.106. The chip was not confirmed in this research.

<a id="trimui-smart"></a>
### TrimUI Smart

`trimui-smart`, None

- Linux: [1.0.0 (20240510)](https://github.com/trimui/firmware_smart/releases/download/v1.0.0/sd_image_recovery_tg2040_trimui_smart_20240510.7z): full package, 73 MB, 2024-06-18, from the maker, link opens. [Page](https://trimui.com/pages/trimui-smart-firmware). SD card recovery image.
- Linux: [1.0.0 (20240510)](https://github.com/trimui/firmware_smart/releases/download/v1.0.0/trimui_tg2040_v1.0.0_20240510.7z): update only, 60 MB, 2024-06-18, from the maker, link opens. [Page](https://trimui.com/pages/trimui-smart-firmware). Update file for a working device.
- Chip firmware for a Linux build: Not found as a list; TrimUI publishes an SDK at https://github.com/trimui/toolchain_sdk_smart_models2.
- Note: Model number TG2040. The chip was not confirmed in this research.

<a id="trimui-smart-pro"></a>
### TrimUI Smart Pro

`trimui-smart-pro`, Allwinner A133P

- Linux: [1.1.1 (20251128)](https://github.com/trimui/firmware_smartpro/releases/download/v1.1.1/sd_recovery_tg5040_smart_pro_v1.1.1_20251128.zip): full package, 2.02 GB, 2025-12-01, from the maker, link opens. [Page](https://trimui.com/pages/trimui-smart-pro-firmware). SD card recovery image.
- Linux: [1.1.1 (20251128)](https://github.com/trimui/firmware_smartpro/releases/download/v1.1.1/trimui_tg5040_20251128_v1.1.1.zip): update only, 251 MB, 2025-12-01, from the maker, link opens. [Page](https://trimui.com/pages/trimui-smart-pro-firmware). Update file for a working device.
- Chip firmware for a Linux build: No complete public list of chip firmware found; TrimUI publishes an SDK at https://github.com/trimui/toolchain_sdk_smartpro and Knulli publishes GPU drivers at https://github.com/knulli-cfw/ge8300-drivers.
- Note: Model number TG5040.

<a id="trimui-smart-pro-s"></a>
### TrimUI Smart Pro S

`trimui-smart-pro-s`, Allwinner A523/T527 class

- Linux: 1.0.2 (20260202): type not stated, 373 MB, 2026-07-28 (file date), third party. [Page](https://archive.org/details/trimui_tg5050_1.0.2_20260202_141411). Uploaded by a third party; TrimUI's GitHub page does not offer this version, so its origin is not confirmed. The date is the upload date.
- Linux: [1.0.1 (20251218)](https://github.com/trimui/firmware_smartpro_s/releases/download/v1.0.1/sd_recovery_tg5050_smart_pro_S_v1.0.1_20251218.7z): full package, 298 MB, 2025-12-22, from the maker, link opens. [Page](https://github.com/trimui/firmware_smartpro_s/releases). SD card recovery image.
- Linux: [1.0.1 (20251218)](https://github.com/trimui/firmware_smartpro_s/releases/download/v1.0.1/trimui_tg5050_20251218_v1.0.1.7z): update only, 281 MB, 2025-12-22, from the maker, link opens. [Page](https://github.com/trimui/firmware_smartpro_s/releases). Update file for a working device.
- Chip firmware for a Linux build: No complete public list of chip firmware found; TrimUI publishes an SDK at https://github.com/trimui/toolchain_sdk_smartpro_s and Knulli publishes GPU drivers at https://github.com/knulli-cfw/mali-g57-sunxi-drivers.
- Note: Model number TG5050. The newest version on the maker's page is 1.0.1; 1.0.2 was found only as a third-party upload. muOS names the chip family A523, Knulli T527.

<a id="unbranded-gb300"></a>
### GB300

`unbranded-gb300`, HCSEMI (MIPS)

- Other: V2: full package, 22 MB, 2024-08-25 (file date), third party. [Page](https://archive.org/details/gb-300-v-2-no-romz.-7z). Upload described as the V2 firmware without games; the content was not checked. The date is the upload date.
- Note: Same device class as the SF2000. Two lines of original firmware exist, V1 (2023) and V2 (July and August 2024); the maker is unknown. Background: https://nummacway.github.io/gb300/.

<a id="unbranded-h36s"></a>
### H36S

`unbranded-h36s`, Allwinner A133 class

- No original firmware found.
- Note: No original firmware found (searched: web, GitHub, archive.org). The chip follows from the muOS image for this device.

<a id="unbranded-ee-clones"></a>
### K36 and other R36S clones with EmuELEC ("EE clones")

`unbranded-ee-clones`, Rockchip RK3326

- No original firmware found.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: No clean original firmware found for K36, K36S, R36T, R36T Max, R36 Ultra, U8, RX6H and similar (searched: web, GitHub, archive.org; handhelds.wiki refused the automated check). For XiFan's own models, including R36 Max, R36 Max 2 and R36 Pro, see the XiFan entries.

<a id="unbranded-ldk"></a>
### LDK Game

`unbranded-ldk`, Ingenic JZ4760

- No original firmware found.
- Note: No original firmware found (searched: web, GitHub; the old collection rs97.bitgala.xyz does not answer). The horizontal and the square model need different files.

<a id="unbranded-r33s"></a>
### R33S

`unbranded-r33s`, Rockchip RK3326

- No original firmware found.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: No original firmware found (searched: web, GitHub, archive.org).

<a id="unbranded-r36s"></a>
### R36S / R35S

`unbranded-r36s`, Rockchip RK3326

- No original firmware found.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: No clean original firmware found (searched: web, GitHub, archive.org). Only private copies of whole SD cards exist, and they contain games, so they are not linked here. Also sold as R36H. The original system is based on ArkOS. Many panels and board revisions exist; keep a copy of the original device-tree files. Some devices sold as R36S have a different chip (see R36SX).

<a id="unbranded-r36s-plus"></a>
### R36S Plus / R36 Plus

`unbranded-r36s-plus`, Rockchip RK3326

- No original firmware found.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: No original firmware found (searched: web, GitHub, archive.org). plumOS describes the original system as based on JELOS.

<a id="unbranded-r36sx"></a>
### R36SX and other MIPS devices sold as R36S (SF3000, GB350, M37 Pro)

`unbranded-r36sx`, Hichip MIPS

- No original firmware found.
- Note: No clean original firmware found. A whole-card copy of the M37 Pro (stock 2.6, 50 GB) is linked at https://github.com/CeloAlvear/M37-PRO-R36S-V2.6-Stock-Backup- and probably contains games. Systems for the RK3326 do not start on these devices. Also seen: R36HD, SF3000HD, SF3100, SF3500.

<a id="unbranded-rs-97"></a>
### RS-97

`unbranded-rs-97`, Ingenic JZ4760

- No original firmware found.
- Note: No original firmware found (searched: web, GitHub; the old collection rs97.bitgala.xyz does not answer). Several board revisions need different files; the installation page of RetroFW has a table.

<a id="xifan-dc35v"></a>
### XiFan DC35V

`xifan-dc35v`, Rockchip RK3326

- Linux: [EmuELEC 20251028](https://github.com/handheld520/XiFan-DC35V/releases/download/20251030/dc35v-EMMC-es-r-20251028.img): full package, 1.12 GB, 2025-10-30 (file date), from the maker, link opens. [Page](https://handheld520.github.io/handheld/DC35V.html). Image for the internal memory. The page belongs to an account that presents itself as XiFan Technology; the content of the image was not checked.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: The maker's page also links ArkOS and ROCKNIX and marks them as not original.

<a id="xifan-dc40v"></a>
### XiFan DC40V

`xifan-dc40v`, Rockchip RK3326

- Linux: [EmuELEC 20251028](https://github.com/handheld520/XiFan-40V/releases/download/20251030/dc40v_es_r_emmc_20251028.img): full package, 2025-10-28 (file date), from the maker, link **dead**. [Page](https://handheld520.github.io/handheld/DC40V.html). The page offers this image on Baidu Netdisk (not opened); its GitHub link answers 404. The date is read from the file name.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: The maker's page also links ArkOS and ROCKNIX and marks them as not original.

<a id="xifan-dc45v"></a>
### XiFan DC45V

`xifan-dc45v`, Rockchip RK3326

- Linux: [EmuELEC 20261127](https://github.com/handheld520/XiFan-DC45V/releases/download/20260316/grc803_dc45v_es_r_emmc_20261127.img): full package, 1.38 GB, 2026-12-11 (file date), from the maker, link opens. [Page](https://handheld520.github.io/handheld/DC45V.html). Image for the internal memory. The page belongs to an account that presents itself as XiFan Technology; the content of the image was not checked.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: The maker's page also links ArkOS and ROCKNIX and marks them as not original. Initial Batocera support is announced for the coming version 45.

<a id="xifan-f35v"></a>
### XiFan F35V

`xifan-f35v`, Rockchip RK3326 (inferred)

- Linux: [EmuELEC 20251028](https://github.com/handheld520/XiFan-F35V/releases/download/20251030/F35V-EMMC-es-r-20251028.img): full package, 2025-10-28 (file date), from the maker, link **dead**. [Page](https://handheld520.github.io/handheld/F35V.html). The page offers this image on Baidu Netdisk (not opened); its GitHub link answers 404. The date is read from the file name.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: The maker's page links ROCKNIX and marks it as not original. The chip is inferred from the sister models.

<a id="xifan-mini40"></a>
### XiFan MINI40

`xifan-mini40`, Rockchip RK3326

- Linux: [EmuELEC 20251231](https://github.com/handheld520/XiFan-MINI40/releases/download/20260201/S0945_RF35MG_YP2025120024_Mymini40_61beee_Dirty_20251231_EMMC_update.img.gz): full package, 1.05 GB, 2026-02-01 (file date), from the maker, link opens. [Page](https://github.com/handheld520/XiFan-MINI40/releases). The link on the device page is misspelled and answers 404; this is the file in the same account's release. Image for the internal memory. The page belongs to an account that presents itself as XiFan Technology; the content of the image was not checked.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: The maker's page also links ArkOS and ROCKNIX and marks them as not original.

<a id="xifan-mymini"></a>
### XiFan MyMini

`xifan-mymini`, Rockchip RK3326

- Linux: [EmuELEC 20260130](https://github.com/handheld520/Mymini/releases/download/20260202/XFMYMINI-V1-B703_ac3b5d_Dirty_20260130_EMMC_update.img.gz): full package, 1.05 GB, 2026-02-02 (file date), from the maker, link opens. [Page](https://handheld520.github.io/handheld/Mymini.html). Image for the internal memory. The page belongs to an account that presents itself as XiFan Technology; the content of the image was not checked.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: The maker's page also links ArkOS and ROCKNIX and marks them as not original.

<a id="xifan-ngp45ht"></a>
### XiFan NGP45HT

`xifan-ngp45ht`, Rockchip RK3562

- Linux: [EmuELEC 20261110](https://github.com/handheld520/XiFan-NGP45HT/releases/download/20261114/NGP45HT_ee_20261110.img): full package, 1.75 GB, 2026-11-14 (file date), from the maker, link opens. [Page](https://handheld520.github.io/handheld/NGP45HT.html). Image for the internal memory. The page belongs to an account that presents itself as XiFan Technology; the content of the image was not checked.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: The maker's page also links ArkOS and ROCKNIX and marks them as not original. The chip is inferred from the linked ArkOS project.

<a id="xifan-r36max"></a>
### XiFan R36 Max

`xifan-r36max`, Rockchip RK3326

- Linux: [EmuELEC 20250912](https://github.com/handheld520/XiFan-R36Max/releases/download/20250927/XFR36MAX-V1-B703_RF3536K4KA_YP2024080072_84fba1_20250912_EMMC_update.img.gz): full package, 1.04 GB, 2025-09-27 (file date), from the maker, link opens. [Page](https://handheld520.github.io/handheld/R36Max.html). Image for the internal memory. The page belongs to an account that presents itself as XiFan Technology; the content of the image was not checked.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: The maker's page also links ArkOS and ROCKNIX and marks them as not original.

<a id="xifan-r36max-2"></a>
### XiFan R36 Max 2

`xifan-r36max-2`, Rockchip RK3326

- Linux: [EmuELEC 20261120](https://github.com/handheld520/XiFan-R36MAX-2/releases/download/20260316/grc803_r36max2_es_r_emmc_20261120.img): full package, 1.38 GB, 2026-12-11 (file date), from the maker, link opens. [Page](https://handheld520.github.io/handheld/R36MAX2.html). Image for the internal memory. The page belongs to an account that presents itself as XiFan Technology; the content of the image was not checked.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: The maker's page also links ArkOS and ROCKNIX and marks them as not original. Initial Batocera support is announced for the coming version 45.

<a id="xifan-r36pro"></a>
### XiFan R36 Pro

`xifan-r36pro`, Rockchip RK3326

- Linux: [EmuELEC 20250911](https://github.com/handheld520/XiFan-R36Pro/releases/download/20250927/XFR36PRO-V1-B703_RF3536K3KA_ZED2024080062_67fc1b_20250911_EMMC_update.img.gz): full package, 1.04 GB, 2025-09-27 (file date), from the maker, link opens. [Page](https://github.com/handheld520/XiFan-R36Pro/releases). Newer than the file linked on the device page. Image for the internal memory. The page belongs to an account that presents itself as XiFan Technology; the content of the image was not checked.
- Linux: [EmuELEC 20250422](https://github.com/handheld520/XiFan-R36Pro/releases/download/20250422/XFR36Pro-V1-B703_RF3536K3KA_ZED2024080062_162ae6_Dirty_20250422_EMMC_update.img.gz): full package, 969 MB, 2025-05-06 (file date), from the maker, link opens. [Page](https://handheld520.github.io/handheld/R36Pro.html). Image for the internal memory. The page belongs to an account that presents itself as XiFan Technology; the content of the image was not checked.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: The device page describes version 20250911 but links the older file 20250422; the newer file is in the same account's releases.

<a id="xifan-rf35h"></a>
### XiFan RF35H

`xifan-rf35h`, Rockchip RK3326

- Linux: [EmuELEC 20251231](https://github.com/handheld520/XiFan-RF35H/releases/download/20260201/XFRF35H-V1-B703-WIFI_70458d_20251231_EMMC_update.img.gz): full package, 1.06 GB, 2026-02-01 (file date), from the maker, link opens. [Page](https://handheld520.github.io/handheld/RF35H.html). Image for the internal memory. The page belongs to an account that presents itself as XiFan Technology; the content of the image was not checked.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: The maker's page also links ArkOS and ROCKNIX and marks them as not original.

<a id="xifan-rf40h"></a>
### XiFan RF40H

`xifan-rf40h`, Rockchip RK3326

- Linux: [EmuELEC 20251231](https://github.com/handheld520/XiFan-RF40H/releases/download/20260201/XFRF40H-V1-B703-WIFI_7fe707_20251231_EMMC_update.img.gz): full package, 1.05 GB, 2026-02-01 (file date), from the maker, link opens. [Page](https://handheld520.github.io/handheld/RF40H.html). Image for the internal memory. The page belongs to an account that presents itself as XiFan Technology; the content of the image was not checked.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: The maker's page also links ArkOS and ROCKNIX and marks them as not original.

<a id="xifan-rf45h"></a>
### XiFan RF45H

`xifan-rf45h`, Rockchip RK3326

- Linux: [EmuELEC 20261113](https://github.com/handheld520/XiFan-RF45H/releases/download/20261114/XFRF45H-XFH8-3-U1-IT-EMMC-20261113.img): full package, 1.38 GB, 2026-11-14 (file date), from the maker, link opens. [Page](https://handheld520.github.io/handheld/RF45H.html). Image for the internal memory. The page belongs to an account that presents itself as XiFan Technology; the content of the image was not checked.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: The maker's page also links ArkOS and ROCKNIX and marks them as not original.

<a id="xifan-rf45v"></a>
### XiFan RF45V

`xifan-rf45v`, Rockchip RK3326

- Linux: [EmuELEC 20261127](https://github.com/handheld520/XiFan-RF45V/releases/download/20260316/grc803_rf45v_es_r_emmc_20261127.img): full package, 1.38 GB, 2026-12-11 (file date), from the maker, link opens. [Page](https://handheld520.github.io/handheld/RF45V.html). Image for the internal memory. The page belongs to an account that presents itself as XiFan Technology; the content of the image was not checked.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: The maker's page also links ArkOS and ROCKNIX and marks them as not original.

<a id="xifan-xf35h"></a>
### XiFan XF35H

`xifan-xf35h`, Rockchip RK3326

- Linux: [EmuELEC 20250911](https://github.com/handheld520/XiFan-XF35H/releases/download/20250926/XF35H-V1-B703_dce6cd_20250911_EMMC_update.img.gz): full package, 1.04 GB, 2025-09-26 (file date), from the maker, link opens. [Page](https://handheld520.github.io/handheld/XF35H.html). Image for the internal memory. The page belongs to an account that presents itself as XiFan Technology; the content of the image was not checked.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: The maker's page also links ArkOS and ROCKNIX and marks them as not original.

<a id="xifan-xf40h"></a>
### XiFan XF40H

`xifan-xf40h`, Rockchip RK3326

- Linux: [EmuELEC 20250908](https://github.com/handheld520/XiFan-XF40H/releases/download/0927/XF40H-V1-B703_44695c_Dirty_20250908_EMMC_update.img.gz): full package, 1.03 GB, 2025-09-26 (file date), from the maker, link opens. [Page](https://handheld520.github.io/handheld/XF40H.html). Image for the internal memory. The page belongs to an account that presents itself as XiFan Technology; the content of the image was not checked.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: The maker's page also links ArkOS and ROCKNIX and marks them as not original.

<a id="xifan-xf40v"></a>
### XiFan XF40V

`xifan-xf40v`, Rockchip RK3326

- Linux: [EmuELEC 20251028](https://github.com/handheld520/XiFan-XF40V/releases/download/20251030/xf40v_es_r_emmc_20251028.img): full package, 1.12 GB, 2025-10-30 (file date), from the maker, link opens. [Page](https://handheld520.github.io/handheld/XF40V.html). Image for the internal memory. The page belongs to an account that presents itself as XiFan Technology; the content of the image was not checked.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: The maker's page also links ArkOS and ROCKNIX and marks them as not original.

<a id="xifan-xf43"></a>
### XiFan XF43

`xifan-xf43`, None

- Linux: [EmuELEC 20250508](https://github.com/handheld520/XiFan-XF43/releases/download/20250508/XF43_V8_Y043-20250508-emmc.img): full package, 1.38 GB, 2025-05-22 (file date), from the maker, link opens. [Page](https://handheld520.github.io/handheld/XF43.html). Image for the internal memory. The page belongs to an account that presents itself as XiFan Technology; the content of the image was not checked.
- Note: No custom firmware found; the maker's page links none. The chip is not stated there, so it is left open.

<a id="xifan-xf45v"></a>
### XiFan XF45V

`xifan-xf45v`, Rockchip RK3326

- Linux: [EmuELEC 20261123](https://github.com/handheld520/XiFan-XF45V/releases/download/20260316/grc803_xf45v_es_r_emmc_20261123.img): full package, 1.38 GB, 2026-12-11 (file date), from the maker, link opens. [Page](https://handheld520.github.io/handheld/XF45V.html). Image for the internal memory. The page belongs to an account that presents itself as XiFan Technology; the content of the image was not checked.
- Chip firmware for a Linux build: ROCKNIX's RK3326 build uses boot files from https://github.com/rockchip-linux/rkbin, ESP8089 Wi-Fi firmware from https://github.com/armbian/firmware and the general linux-firmware.git (git.kernel.org); it carries no files that belong to one device.
- Note: The maker's page also links ArkOS and ROCKNIX and marks them as not original. Initial Batocera support is announced for the coming version 45.

<a id="zpg-a1-unicorn"></a>
### ZPG A1 Unicorn

`zpg-a1-unicorn`, MediaTek Helio G99

- No original firmware found.
- Note: No download page of the maker found. The only package found is a test build. Only an internal test build of unclear origin was also found; it is not listed.
