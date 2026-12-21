import time
from machine import Pin, TouchPad, SoftI2C
import ssd1306

PROG_DOTYKU = 300
CZAS_KRESKI = 250
CZAS_WYSYLKI = 800

dotyk = TouchPad(Pin(15))
led = Pin(4, Pin.OUT)
i2c = SoftI2C(scl=Pin(22), sda=Pin(21))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

def pokaz_na_oled(linia1, linia2=""):
    oled.fill(0)
    oled.text(linia1, 0, 0)
    oled.text(linia2, 0, 24)
    oled.show()

led.off()
pokaz_na_oled("GOTOWE USB", "Dotknij przewodu")

morse_buffer = ""
last_release_time = 0

while True:
    wartosc = dotyk.read()
    if wartosc < PROG_DOTYKU:
        press_start = time.ticks_ms()
        led.on()
        time.sleep_ms(30)
        while dotyk.read() < PROG_DOTYKU:
            time.sleep_ms(10)
        led.off()
        duration = time.ticks_diff(time.ticks_ms(), press_start)
        if duration > 40:
            morse_buffer += "." if duration < CZAS_KRESKI else "-"
            pokaz_na_oled("NADAWANIE:", f"Kod: {morse_buffer}")
            last_release_time = time.ticks_ms()
        time.sleep_ms(30)

    if morse_buffer != "" and wartosc >= PROG_DOTYKU:
        if time.ticks_diff(time.ticks_ms(), last_release_time) > CZAS_WYSYLKI:
            print(f"MORSE:{morse_buffer}")
            pokaz_na_oled("WYSLANO USB:", morse_buffer)
            morse_buffer = ""
    time.sleep_ms(20)

