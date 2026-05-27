"""
Fast USB HID Emulation for Pico W (MicroPython RP2 port)
Requires MicroPython >= 1.24.0 for RP2 (includes usb_hid compatibility layer)

HID Report format (8 bytes):
  [0] = Modifier keys (bitfield)
  [1] = Reserved (always 0)
  [2] = Keycode 1
  [3] = Keycode 2
  [4] = Keycode 3
  [5] = Keycode 4
  [6] = Keycode 5
  [7] = Keycode 6
"""
import time
import usb_hid

# HID Modifier bitmasks
MODIFIER_CTRL  = 0x01
MODIFIER_SHIFT = 0x02
MODIFIER_ALT   = 0x04
MODIFIER_GUI   = 0x08  # Windows/Cmd key

# HID Keycodes
KEYCODES = {
    "A": 0x04, "B": 0x05, "C": 0x06, "D": 0x07,
    "E": 0x08, "F": 0x09, "G": 0x0A, "H": 0x0B,
    "I": 0x0C, "J": 0x0D, "K": 0x0E, "L": 0x0F,
    "M": 0x10, "N": 0x11, "O": 0x12, "P": 0x13,
    "Q": 0x14, "R": 0x15, "S": 0x16, "T": 0x17,
    "U": 0x18, "V": 0x19, "W": 0x1A, "X": 0x1B,
    "Y": 0x1C, "Z": 0x1D,
    "0": 0x27, "1": 0x1E, "2": 0x1F, "3": 0x20,
    "4": 0x21, "5": 0x22, "6": 0x23, "7": 0x24,
    "8": 0x25, "9": 0x26,
    "WINDOWS": 0xE3, "GUI": 0xE3, "CMD": 0xE7,
    "ENTER": 0x28, "ESCAPE": 0x29,
    "BACKSPACE": 0x2A, "SPACE": 0x2C,
    "TAB": 0x2B,
    "CTRL": 0xE0, "SHIFT": 0xE1, "ALT": 0xE2,
    "SHIFT_LEFT": 0xE1, "CTRL_LEFT": 0xE0,
    "UP": 0x52, "DOWN": 0x51, "LEFT": 0x50, "RIGHT": 0x4F,
    "DELETE": 0x4C,
}


def _resolve_modifier(keycode):
    """Return (modifier_bitfield, effective_keycode) handling modifier keys."""
    if keycode in (0xE0,):  # CTRL
        return MODIFIER_CTRL, 0
    if keycode in (0xE1,):  # SHIFT
        return MODIFIER_SHIFT, 0
    if keycode in (0xE2,):  # ALT
        return MODIFIER_ALT, 0
    if keycode in (0xE3, 0xE7):  # WINDOWS / CMD
        return MODIFIER_GUI, 0
    return 0, keycode


class HIDKeyboard:
    def __init__(self):
        self.device = usb_hid.devices[0]   # Keyboard device
        self.report = bytearray(8)          # 8-byte HID report

    def _send(self):
        self.device.send_report(self.report)

    def press(self, keycode, modifier=0):
        """Press a single key (optionally with a modifier bitmask)."""
        self.report[0] = modifier
        self.report[2] = keycode
        self._send()

    def release(self):
        """Release all keys."""
        self.report[0] = 0
        self.report[2] = 0
        self.report[3] = 0
        self.report[4] = 0
        self.report[5] = 0
        self.report[6] = 0
        self.report[7] = 0
        self._send()

    def type_string(self, text, speed=50):
        """Type a string character by character, handling case."""
        for char in text:
            upper = char.upper()
            if upper in KEYCODES:
                kc = KEYCODES[upper]
                # Check if we need a shift modifier
                mod = MODIFIER_SHIFT if char.isupper() else 0
                self.press(kc, mod)
                time.sleep_ms(speed)
                self.release()
            elif char == "\n":
                self.press(KEYCODES["ENTER"])
                time.sleep_ms(speed)
                self.release()
            time.sleep_ms(10)

    def combo(self, *keys):
        """Press and release a combination of keys simultaneously.
        
        Modifier keycodes (0xE0-0xE7) are converted to modifier bitfields.
        Regular keycodes are placed in the report's key slots.
        """
        modifier = 0
        regular_keys = []
        for k in keys:
            mod_bit, effective = _resolve_modifier(k)
            modifier |= mod_bit
            if effective != 0:
                regular_keys.append(effective)

        self.report[0] = modifier
        # Place up to 6 regular keys in slots [2]–[7]
        for i in range(min(len(regular_keys), 6)):
            self.report[2 + i] = regular_keys[i]
        self._send()
        time.sleep_ms(100)
        self.release()


# Quick macros
def run_rickroll(hid):
    hid.combo(KEYCODES["WINDOWS"], KEYCODES["R"])
    time.sleep_ms(500)
    hid.type_string("notepad")
    hid.press(KEYCODES["ENTER"])
    hid.release()
    time.sleep_ms(1000)
    lyrics = (
        "Never gonna give you up\n"
        "Never gonna let you down\n"
        "Never gonna run around and desert you"
    )
    hid.type_string(lyrics, 30)
