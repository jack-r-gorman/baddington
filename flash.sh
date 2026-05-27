#!/bin/bash
set -e

MOUNT_POINT="/media/$USER/RPI-RP2"
FIRMWARE_FILE="$(dirname "$0")/firmware/micropython.uf2"

echo "[*] Pico W BadUSB - Flash Script"

# Check if firmware file exists
if [ ! -f "$FIRMWARE_FILE" ]; then
    echo "[-] Firmware file not found: $FIRMWARE_FILE"
    echo "[*] Download MicroPython UF2 from: https://micropython.org/download/RPI_PICO_W/"
    echo "[*] Save as: firmware/micropython.uf2"
    exit 1
fi

# Check if Pico is mounted in BOOTSEL mode
if [ ! -d "$MOUNT_POINT" ]; then
    echo "[-] Pico not mounted at $MOUNT_POINT"
    echo "[*] Hold BOOTSEL button and plug in USB"
    exit 1
fi

echo "[+] Flashing MicroPython firmware..."
cp "$FIRMWARE_FILE" "$MOUNT_POINT/"
sync
echo "[+] Firmware flashed. Pico will reboot."
echo ""
echo "[*] After reboot, copy the project files:"
echo "    - scripts/       -> Pico root (/scripts/)"
echo "    - payloads/      -> Pico root (/payloads/)"
echo "    - config.json    -> Pico root (/config.json)"
echo "[*] main.py auto-runs on boot if named main.py at root"
