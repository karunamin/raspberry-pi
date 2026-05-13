from gpiozero import Button, LED
from time import sleep

button1 = Button(15)
button2 = Button(18)
led = LED(3, active_high=False)

try:
	while True:
		if button1.is_pressed:
			print("Bettery on")
			led.on()
		elif button2.is_pressed:
			print("Bettery off")
			led.off()

		sleep(0.1)

except KeyboardInterrupt:
	print("\n exit")
