from gpiozero import LED
import smbus
import time

led = LED(15, active_high=False)
bus = smbus.SMBus(1)
ADDR = 0x48

A0 = 0x40
A1 = 0x41
A2 = 0x42
A3 = 0x43

def read_cds():
	bus.write_byte(ADDR, A2)	# AIN1
	bus.read_byte(ADDR)
	return bus.read_byte(ADDR)

try:
	while True:
		val = read_cds()
		light = int(val/255*100)
		if light > 50:
			led.off()
		else:
			led.on()

		print("CDS:", light)
		time.sleep(0.5)

except KeyboardInterrupt:
	print("종 료")
