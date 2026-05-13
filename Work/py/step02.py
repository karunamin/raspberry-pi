from gpiozero import DigitalOutputDevice
import time

IN1 = DigitalOutputDevice(17)
IN2 = DigitalOutputDevice(27)
IN3 = DigitalOutputDevice(22)
IN4 = DigitalOutputDevice(23)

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

def step(delay=0.002):
	for seq in SEQ:
		for pin, val in zip(pins, seq):
			if val:
				pin.on()
			else:
				pin.off()
		time.sleep(delay)

def step_reverse(delay=0.002):
	for seq in reversed(SEQ):
		for pin, val in zip(pins, seq):
			if val:
				pin.on()
			else:
				pin.off()
		time.sleep(delay)

try:
	print("정방향 회전")
	for _ in range(512):
		step()

	time.sleep(1)

	print("역방향 회전")
	for _ in range(512):
		step_reverse()

except KeyboardInterrupt:
	print("종료")

finally:
	for pin in pins:
		pin.off()

