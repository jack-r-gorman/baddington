"""
OLED Display Driver (SSD1306 via I2C)
"""
def setup_screen():
    try:
        from machine import Pin, I2C
        import ssd1306
        i2c = I2C(0, scl=Pin(9), sda=Pin(8), freq=400000)
        oled = ssd1306.SSD1306_I2C(128, 64, i2c)
        oled.text("Pico W BadUSB", 0, 0)
        oled.text("[*] Ready", 0, 10)
        oled.show()
        return oled
    except Exception:
        return None
