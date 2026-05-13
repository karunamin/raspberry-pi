import smbus
import time
from gpiozero import Button

bus = smbus.SMBus(1)
ADDR = 0x48

button = Button(21)

def read_adc(channel):
	bus.write_byte(ADDR, 0x40 | channel)
	bus.read_byte(ADDR)
	return bus.read_byte(ADDR)

try:
	while True:
		x = read_adc(0)
		y = read_adc(1)
		sw = button.is_pressed

		print(f"X: {x}, Y: {y}, SW: {sw}")
		time.sleep(0.5)

except KeyboardInterrupt:
	print("종료")
