from gpiozero import Button, LED
from time import sleep

button = Button(15)
ledblue = LED(3, active_high=False)
ledgreen = LED(4, active_high=False)
ledred = LED(17, active_high=False)

i = 0

try:
	while True:
		if button.is_pressed and not prev:

			if i == 0:
				print("green button pressed")
				ledgreen.on()
				ledred.off()
				ledblue.off()
				i = 1
			elif i == 1:
				print("red button pressed")
				ledgreen.off()
				ledred.on()
				ledblue.off()
				i = 2
			elif i == 2:
				print("blue button pressed")
				ledgreen.off()
				ledred.off()
				ledblue.on()
				i = 0

		prev = button.is_pressed
		sleep(0.2)

	sleep(0.1)

except KeyboardInterrupt:
	print("\n exit")
