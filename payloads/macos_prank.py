"""macOS Prank Payload"""
import time
import hid_emulation as hid


def run():
    k = hid.HIDKeyboard()
    # Cmd+Space to open Spotlight
    k.combo(hid.KEYCODES["CMD"], hid.KEYCODES["SPACE"])
    time.sleep_ms(200)
    k.type_string("Terminal")
    k.press(hid.KEYCODES["ENTER"])
    k.release()
