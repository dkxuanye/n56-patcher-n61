# iPhone 6 (N61)

Device `n61`: `N61AP` / `iPhone7,2`, Apple A8 (`T7000`, `CPID 0x7000`, `BDID 0x06`). Native firmware is iOS 12.5.8 (`16H88`); ported systems install onto independent APFS `System` / `Data` volumes alongside native iOS 12 (`s1/s2`) and boot tethered via checkm8 DFU.

This port builds on [CelestialSayuki/refract](https://github.com/CelestialSayuki/refract) under GPL-3.0 and adds native N61 hardware descriptors (`devices/n61.py`, `ports/n61.py`, `core/native_device.py`, `patches/n61/donor_whitelist.py`) for both **iOS 15.8.8 (`19H422`)** and **iOS 16.7.16 (`20H392`)**.

## Common Preparation

Place the native iPhone 6 IPSW under `ipsw/`:

```text
ipsw/iPhone_4.7_12.5.8_16H88_Restore.ipsw          # N61 native iOS 12.5.8
```

Generate the iOS 12.5.8 SSH ramdisk once in DFU mode (or let `refract.py` generate it automatically on first run):

```sh
cd tools/SSHRD_Script && ./sshrd.sh 12.5.8
```

> [!NOTE]
> Use a **USB-A to Lightning** connection for checkm8 DFU exploitation and untrusted image boot on A8 (`T7000`). When multiple device definitions exist (`n56`, `n61`), pass `--device n61` on CLI commands.

## iOS 15.8.8 (`n61-ios15`)

Uses J96 (`iPad mini 4`) 15.8.8 kernel + base system and N66 (`iPhone 6s Plus`) 15.8.8 drivers/iPhone companion assets, adapted to native N61 hardware. Place under `ipsw/`:

```text
ipsw/iPhone_5.5_15.8.8_19H422_Restore.ipsw         # N66 15.8.8
ipsw/iPad_64bit_TouchID_15.8.8_19H422_Restore.ipsw # J96 15.8.8
```

Install and boot:

```sh
.venv/bin/python refract.py --device n61 slots identify
sudo .venv/bin/python refract.py all --device n61 --system new:15
# Subsequent DFU boots:
.venv/bin/python refract.py boot --device n61 --system 15-1
```

## iOS 16.7.16 (`n61-ios16`)

Uses tvOS 16.6 (`20M73`, `J42d` A8) kernel with 34 hardware/SEP/sandbox/KPF transforms and iPhone 8 Plus (`20H392`, `D21`) SystemOS + flattened SystemOS/AppOS Cryptexes + 4K-page re-signed `dyld_shared_cache`. Place under `ipsw/` (in addition to the 12.5.8 and 15.8.8 donor inputs above):

```text
ipsw/AppleTV5,3_16.6_20M73_Restore.ipsw            # J42d tvOS 16.6
ipsw/iPhone_5.5_P3_16.7.16_20H392_Restore.ipsw     # D21 iOS 16.7.16
```

Install and boot:

```sh
.venv/bin/python refract.py --device n61 slots identify
sudo .venv/bin/python refract.py all --device n61 --system new:16
# Subsequent DFU boots:
.venv/bin/python refract.py boot --device n61 --system 16-1
# Safe mode (skip rc.d & tweak daemons):
.venv/bin/python refract.py boot --device n61 --system 16-1 --safe-mode
```

## Native N61 Hardware Adaptations

- **Display & Boot Logo**: Native 4.7" 750×1334 `@2x` logo (`applelogo@2x~iphone.im4p` with SSHRD fallback), Chestnut display PMU + Pinot LCD panel.
- **Multitouch & Proximity**: Native `multi-touch,n61` DeviceTree alias, `AppleMultitouchSPIN61` (`C1,N61` / `C1F59,1` + `N61.mtprops`), and `backboardd` integrated-proximity `InputDetectionMode`.
- **Wi-Fi & Bluetooth**: Native BCM4345B1 **`tempranillo`** (`tempranillo.trx`, `.clmb`, `.txcb`) with 3 verified hashstore entries, `bluetoothd` N61 `product-id` matching, and re-signed native `16H88` `BlueTool`.
- **Thermal & Jetsam**: Imported native `16H88` N61 `ThermalMonitor` class (`0x43a35`, 2-word filter state), `N61AP-Info.plist`, and `jetsamproperties.N61.plist`.
- **Camera & Audio**: H6ISP / HDR / SIS media plugins with native `N61` `AVCaptureSession.plist` & `CameraSetup.plist`, `AVGestalt` (`N56-N61-J71t-J72t`), and `CS42L67` audio codec + `N61` audio tunings.
- **Motion, Baseband & SEP**: Oscar M8 (`0x35` dispatch table entries in `locationd`, `CoreLocation`, `CoreMotion`), native `Mav10` baseband firmware + device `bbticket.der`, and legacy iOS 12 SEP / SKS / activation bridges.
