"""
Pico W Wi-Fi Manager
Handles connection, AP mode, and HTTP payload fetching.

For HTTPS: requires 'ussl' module (bundled with MicroPython RP2).
For HTTP: uses raw sockets.
"""
import network
import time
import socket
import machine


class WiFiManager:
    def __init__(self, ssid="", password=""):
        self.ssid = ssid
        self.password = password
        self.wlan = network.WLAN(network.STA_IF)

    def connect(self, timeout=10):
        """Connect to WiFi. Falls back to AP mode on failure."""
        if not self.ssid or self.ssid == "YOUR_SSID":
            print("[*] No valid SSID configured, starting AP mode")
            self.start_ap()
            return False

        self.wlan.active(True)
        self.wlan.connect(self.ssid, self.password)
        print("[*] Connecting to", self.ssid)

        for _ in range(timeout * 10):
            if self.wlan.isconnected():
                ip = self.wlan.ifconfig()[0]
                print("[+] Connected:", ip)
                return True
            time.sleep(0.1)

        print("[-] Connection timed out, falling back to AP")
        self.start_ap()
        return False

    def start_ap(self, ap_ssid="PicoBadUSB", password="12345678"):
        ap = network.WLAN(network.AP_IF)
        ap.active(True)
        ap.config(essid=ap_ssid, password=password, channel=6)
        print("[+] AP Started:", ap_ssid)

    def is_connected(self):
        return self.wlan.isconnected()

    def http_download(self, url, use_ssl=False):
        """Download payload from a URL.

        For HTTPS set use_ssl=True (requires 'ussl' module).
        Expected url format: '/path/to/payload.py' on raw.githubusercontent.com
        """
        try:
            host = "raw.githubusercontent.com"
            port = 443 if use_ssl else 80
            addr = socket.getaddrinfo(host, port)[0][-1]

            s = socket.socket()
            s.settimeout(10)
            s.connect(addr)

            if use_ssl:
                import ussl

                s = ussl.wrap_socket(s)

            request = "GET {} HTTP/1.0\r\nHost: {}\r\nConnection: close\r\n\r\n".format(
                url, host
            )
            s.write(request.encode())

            resp = b""
            while True:
                chunk = s.recv(512)
                if not chunk:
                    break
                resp += chunk
            s.close()

            # Strip HTTP headers
            idx = resp.find(b"\r\n\r\n")
            if idx != -1:
                return resp[idx + 4 :]
            return resp

        except Exception as e:
            print("[-] Download failed:", e)
        return b""
