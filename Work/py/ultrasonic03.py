from gpiozero import DistanceSensor, PWMOutputDevice
from time import sleep
import statistics

sensor = DistanceSensor(echo=24, trigger=23)
buzzer = PWMOutputDevice(21)

def get_distance_cm(samples=5):
	values = []
	for _ in range(samples):
		dist = sensor.distance * 100
		values.append(dist)
		sleep(0.01)
	return statistics.mean(values)


try:
	while True:
		dist = get_distance_cm()
		if dist < 10:
			buzzer.frequency = 1000
			buzzer.value = 0.5
			print(f" 거리: {dist:.1f} cm")
			sleep(0.1)

		elif dist < 50:
			interval = max(0.01, dist / 200)
			buzzer.frequency = 440 + (50 - dist) * 10

			buzzer.value = 0.5
			sleep(0.05)
			buzzer.off()


			sleep(interval)

			print(f" 거리: {dist:.1f} cm | 간격: {interval:.2f}s")

		else:
			buzzer.off()
			print(f"거리: {dist:.1f} cm", end="\r")
			sleep(0.1)


except KeyboardInterrupt:
	pass

finally:
	sensor.close()
