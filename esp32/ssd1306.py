from machine import Pin, I2C
import ssd1306
import time

# --- CONFIGURAZIONE PIN HELTEC V3 ---
# Sulla V3 i pin sono fissi: SDA=17, SCL=18, RST=21
oled_width = 128
oled_height = 64

# Reset dell'OLED (Fondamentale per la V3!)
rst = Pin(21, Pin.OUT)
rst.value(0)
time.sleep(0.1)
rst.value(1)

# Inizializzazione I2C
i2c = I2C(1, scl=Pin(18), sda=Pin(17), freq=400000)

# Creazione oggetto display
oled = ssd1306.SSD1306_I2C(oled_width, oled_height, i2c)
print("CIAO")
# --- SCRIVIAMO QUALCOSA ---
oled.fill(0) # Pulisce lo schermo (nero)
oled.text('Smart Hive', 0, 0)
oled.text('Setup OK!', 0, 10)
oled.text('Ciao Api :)', 0, 30)
oled.show()  # Questo comando invia effettivamente i dati allo schermo