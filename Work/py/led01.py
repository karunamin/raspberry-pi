from gpiozero import LED
from time import sleep

led1 = LED(14, active_high=False)
led2 = LED(15, active_high=False)
led3 = LED(28, active_high=False)

while True:

	led1.off()
	led2.off()
	led3.off()
	sleep(0.5)

	led1.on()
	sleep(0.5)

	led1.off()
#	sleep(0.5)

	led2.on()
	sleep(0.5)

	led2.off()
#	sleep(0.5)

	led3.on()
	sleep(0.5)

	led3.off()
#	sleep(0.5)
