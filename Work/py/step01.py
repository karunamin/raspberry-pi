from gpiozero import DigitalOutputDevice
import time

pins = [
	DigitalOutputDevice(17),
	DigitalOutputDevice(27),
	DigitalOutputDevice(22),
	DigitalOutputDevice(23)
]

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

def rotate_steps(steps, delay=0.002):
	for _ in range(steps):
		for pattern in SEQ:
			for pin, val in zip(pins, pattern):
				pin.value = val
			time.sleep(delay)

try:
	print("90도 회전 시작")

	rotate_steps(512)

	print("완료")

except KeyboardInterrupt:
	print("중단")

finally:
	for pin in pins:
		pin.off()
