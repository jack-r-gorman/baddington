"""
Raspberry Pi Pico W - BadUSB Entry Point
Place this file at the root of the Pico filesystem for auto-boot.
"""
import time
import sys
import ujson as json
import os

# Add scripts/ and payloads/ to module search path
for d in ("scripts", "payloads"):
    if d not in sys.path:
        sys.path.insert(0, d)

CONFIG_FILE = "config.json"


def load_config():
    try:
        with open(CONFIG_FILE, "r") as f:
            return json.load(f)
    except Exception:
        return {
            "ssid": "YOUR_SSID",
            "password": "YOUR_PASSWORD",
            "screen_type": "ssd1306",
            "trigger_delay_ms": 500,
            "payload_queue": ["windows_rickroll"],
        }


def main():
    cfg = load_config()

    # Initialize display
    screen = None
    if cfg.get("screen_type") == "ssd1306":
        try:
            import display_driver

            screen = display_driver.setup_screen()
        except Exception as e:
            print("[-] Display init failed:", e)

    print("[*] Pico W BadUSB Init")
    if screen:
        screen.text("[*] Boot", 0, 20)
        screen.show()
    time.sleep_ms(cfg.get("trigger_delay_ms", 500))

    # Execute payload queue
    for payload_name in cfg.get("payload_queue", []):
        print("[*] Loading payload:", payload_name)
        try:
            # Remove cached module if re-running
            if payload_name in sys.modules:
                del sys.modules[payload_name]
            mod = __import__(payload_name)
            if hasattr(mod, "run"):
                mod.run()
            else:
                print("[-] No run() function in", payload_name)
        except Exception as e:
            print("[-] Payload failed:", e)
            if screen:
                screen.text("[-] Error", 0, 30)
                screen.show()

    print("[+] Execution complete")
    if screen:
        screen.text("[+] Done", 0, 40)
        screen.show()


if __name__ == "__main__":
    main()
