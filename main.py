from machine import Pin, I2C
import utime
from ssd1306 import SSD1306_I2C
import ustruct

# Инициализация I2C
i2c = I2C(0, scl=Pin(1), sda=Pin(0), freq=400000)

# Адреса устройств
HTU21D_ADDR = 0x40
SSD1306_ADDR = 0x3C
# Чтение флеш памяти. Список файлов и директорий
import os
print(os.listdir())  

# Команды HTU21D
CMD_READ_TEMP = 0xF3
CMD_READ_HUM = 0xF5
CMD_RESET = 0xFE

# Инициализация дисплея
oled = SSD1306_I2C(128, 64, i2c, addr=SSD1306_ADDR)

def reset_htu21d():
    i2c.writeto(HTU21D_ADDR, bytearray([CMD_RESET]))
    utime.sleep_ms(15)

def read_temperature():
    i2c.writeto(HTU21D_ADDR, bytearray([CMD_READ_TEMP]))
    utime.sleep_ms(50)
    data = i2c.readfrom(HTU21D_ADDR, 3)
    raw_temp = ustruct.unpack('>H', data[0:2])[0]
    temp = -46.85 + (175.72 * raw_temp / 65536)
    return temp

def read_humidity():
    i2c.writeto(HTU21D_ADDR, bytearray([CMD_READ_HUM]))
    utime.sleep_ms(50)
    data = i2c.readfrom(HTU21D_ADDR, 3)
    raw_hum = ustruct.unpack('>H', data[0:2])[0]
    hum = -6 + (125.0 * raw_hum / 65536)
    return hum

def update_display(temp, hum):
    oled.fill(0)
    oled.text("HTU21D Sensor", 0, 0)
    oled.text("Temp: {:.1f}C".format(temp), 0, 20)
    oled.text("Hum: {:.1f}%".format(hum), 0, 40)
    oled.show()

def main():
    reset_htu21d()
    
    while True:
        try:
            temp = read_temperature()
            hum = read_humidity()
            update_display(temp, hum)
            print("Temperature: {:.1f}C, Humidity: {:.1f}%".format(temp, hum))
        except Exception as e:
            print("Error:", e)
            reset_htu21d()
        
        utime.sleep(2)

if __name__ == "__main__":
    main()