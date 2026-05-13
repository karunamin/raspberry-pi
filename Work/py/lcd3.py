from RPLCD.i2c import CharLCD
from gpiozero import DistanceSensor
from time import sleep

lcd = CharLCD(
	i2c_expander='PCF8574',
	address = 0x27,
	port = 1,
	cols = 16,
	rows = 2,
	charmap = 'A00'
)

sensor = DistanceSensor(echo=24, trigger=23)

print("센서작동시작")

try:
	lcd.clear
	while True:
		cm = sensor.distance * 100

		lcd.cursor_pos =(0, 0)
		lcd.write_string(f"거리: {cm:5.1f}cm")

		sleep(0.2)


except KeyboardInterrupt:
	print("센서 작동 종료")

finally:
	lcd.clear()
	lcd.close(clear=True)
	sensor.close()
