
from RPLCD.i2c import CharLCD
import time

lcd = CharLCD(
	i2c_expander='PCF8574',
	address=0x27,
	port=1,
	cols=16,
	rows=2,
	charmap='A00'
)

try:
	lcd.clear()
	for gugu in range(2, 10):
		for i in range(1, 10):
			lcd.cursor_pos = (0, 0)
			lcd.write_string(f"--- {gugu} ---")

			lcd.cursor_pos = (1, 0)
			lcd.write_string(f"{gugu} x {i} = {gugu*i}")

			time.sleep(1)
			lcd.clear

except KeyboardInterrupt:
	pass
finally:
	lcd.clear()
	lcd.close(clear=True)





