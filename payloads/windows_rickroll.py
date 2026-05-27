"""Windows Rickroll Payload - Optimized for speed"""
import hid_emulation as hid


def run():
    k = hid.HIDKeyboard()
    hid.run_rickroll(k)
