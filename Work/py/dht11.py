import time
import board
import adafruit_dht

dht = adafruit_dht.DHT11(board.D4)

try:
	print("DHT11 온습도 측정 시작")

	while True:
		try:
			temp = dht.temperature
			humi = dht.humidity

			if temp is not None and humi is not None:
				print(f"Temp: {temp:.1f}C / Humi: {humi:.1f}%")
			else:
				print("Faild to measure")

		except RuntimeError as e:
			print("Failed, restart:", e)

		time.sleep(2)

except KeyboardInterrupt:
	print("exit")

finally:
	dht.exit()
