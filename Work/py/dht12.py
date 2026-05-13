from RPLCD.i2c import CharLCD
from time import sleep
import board
import adafruit_dht

lcd = CharLCD(
	i2c_expander='PCF8574',
	address = 0x27,
	port = 1,
	cols = 16,
	rows = 2,
	charmap = 'A00'
)

dht = adafruit_dht.DHT11(board.D4)

try:
	print("DHT11 온습도 측정 시작")
	lcd.clear
	while True:
		try:
			temp = dht.temperature
			humi = dht.humidity
			lcd.cursor_pos = (0, 0)

			if temp is not None and humi is not None:
				print(f"Temp: {temp:.1f}C / Humi: {humi:.1f}%")
				lcd.write_string(f"Temp: {temp:.1f}C")
				lcd.cursor_pos = (1, 0)
				lcd.write_string(f"Humi: {humi:.1f}%")
			else:
				print("Faild to measure")
				lcd.write_string("Faild to measure")

		except RuntimeError as e:
			print("Failed, restart:", e)

		sleep(1.5)

except KeyboardInterrupt:
	print("exit")

finally:
	dht.exit()
	lcd.clear()
	lcd.close(clear=True)

