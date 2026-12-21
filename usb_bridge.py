import serial
import requests

PORT = "COM3"  # <-- Zmień na swój port COM
ser = serial.Serial(PORT, 115200, timeout=1)
print(f"Nasłuchiwanie na {PORT}...")

while True:
    line = ser.readline().decode("utf-8", errors="ignore").strip()
    if line.startswith("MORSE:"):
        code = line.split("MORSE:")[1]
        print("Odebrano z USB:", code)
        try:
            requests.post("http://127.0.0.1:8000/morse", json={"code": code})
        except Exception as e:
            print("Błąd wysyłania do FastAPI:", e)
