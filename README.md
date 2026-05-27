# Raspberry Pi Pico W — BadUSB

Fast, WiFi-capable USB HID BadUSB device with optional OLED status display.

## Features

- Fast USB HID keyboard emulation (HID report mode)
- Pico W Wi-Fi payload fetching (HTTP/HTTPS)
- SSD1306 128×64 OLED status display via I2C
- MicroPython >= 1.24.0 based (RP2 port)
- Configurable payload queue via JSON
- Automatic AP fallback when WiFi unavailable

## Wiring — OLED Display (SSD1306)

| Signal | Pico W GPIO |
|--------|-------------|
| SDA    | GP8         |
| SCL    | GP9         |
| VCC    | 3V3         |
| GND    | GND         |

GP8/GP9 is an I2C0 alternate pin mapping on the Pico W.

## MicroPython Version Requirement

**MicroPython >= 1.24.0** for the RP2 port is required.
This version includes the `usb_hid` compatibility module.
Download: https://micropython.org/download/RPI_PICO_W/

## Setup

1. **Flash MicroPython**
   - Hold the BOOTSEL button on the Pico W
   - Connect USB to your computer
   - A `RPI-RP2` drive will appear
   - Copy `firmware/micropython.uf2` to the drive
   - Run: `bash flash.sh`

2. **Copy Project Files**
   After the firmware flashes and the drive reappears as `CIRCUITPY`/`PYBFLASH`:
   ```
   /                    (root of Pico filesystem)
   ├── main.py           (auto-runs on boot — MUST be at root)
   ├── config.json       (edit with your WiFi SSID/password)
   ├── scripts/
   │   ├── hid_emulation.py
   │   ├── display_driver.py
   │   └── wifi_manager.py
   └── payloads/
       ├── windows_rickroll.py
       ├── linux_reverse_shell.py
       └── macos_prank.py
   ```

3. **Configure WiFi** (optional)
   Edit `config.json` with your network credentials. If left at defaults,
   the device starts in AP mode (SSID: `PicoBadUSB`, password: `12345678`).

4. **Reboot** — `main.py` will auto-execute on boot.

## Payload Queue

The `payload_queue` field in `config.json` lists payload module names
(without `.py` extension) to run in order:

```json
{
  "payload_queue": ["windows_rickroll", "macos_prank"]
}
```

Each payload module must define a `run()` function.

## Adding Custom Payloads

1. Create a `.py` file in `payloads/`
2. Implement a `run()` function
3. Import `hid_emulation` for HID operations:
   ```python
   import hid_emulation as hid

   def run():
       k = hid.HIDKeyboard()
       k.combo(hid.KEYCODES["WINDOWS"], hid.KEYCODES["R"])
       # ... your payload logic
   ```

## File Structure

```
raspberry-pi-pico-bad-usb/
├── main.py                  # Root entry point (auto-runs)
├── config.json              # Device configuration
├── flash.sh                 # Firmware flashing helper
├── README.md
├── scripts/
│   ├── __init__.py
│   ├── hid_emulation.py     # USB HID keyboard engine
│   ├── display_driver.py    # SSD1306 OLED driver (I2C)
│   └── wifi_manager.py      # WiFi + HTTP payload fetching
├── payloads/
│   ├── __init__.py
│   ├── windows_rickroll.py
│   ├── linux_reverse_shell.py
│   └── macos_prank.py
├── firmware/                # Place micropython.uf2 here
│   └── micropython.uf2
└── docs/                    # Documentation
```

## Disclaimer

This project is for educational and authorized security testing purposes only.
Do not use on systems you do not own or have explicit permission to test.
