from gpiozero import DigitalOutputDevice, Button
import time

IN1 = DigitalOutputDevice(17)
IN2 = DigitalOutputDevice(27)
IN3 = DigitalOutputDevice(22)
IN4 = DigitalOutputDevice(23)

button1 = Button(21, pull_up=True)
button2 = Button(20, pull_up=True)

SEQ = [
	[1,0,0,0],
	[1,1,0,0],
	[0,1,0,0],
	[0,1,1,0],
	[0,0,1,0],
	[0,0,1,1],
	[0,0,0,1],
	[1,0,0,1]
]

pins = [IN1, IN2, IN3, IN4]

def step(sequence, delay=0.002):
	for seq in sequence:
		for pin, val in zip(pins, seq):
			if val:
				pin.on()
			else:
				pin.off()
		time.sleep(delay)

try:
	print("버튼을 누르세오")

	while True:
		if button1.is_pressed:
			print("정방향회전")
			step(SEQ)
		elif button2.is_pressed:
			print("역방향회전")
			step(reversed(SEQ))
		else:
			for pin in pins:
				pin.off()



except KeyboardInterrupt:
	print("종료")

finally:
	for pin in pins:
		pin.off()
