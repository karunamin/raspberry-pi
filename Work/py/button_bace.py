from gpiozero import Button
from time import sleep

button = Button(2)

try:
	while True:
		if button.is_pressed:
			print("Button is pressed")
			sleep(0.)
		else:
			print("Button is not pressed")
			sleep(0.5)
except KeyboardInterrupt:
	print("\n exit")
