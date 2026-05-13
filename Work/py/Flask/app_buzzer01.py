from flask import Flask, render_template, redirect, url_for
from gpiozero import LED, PWMOutputDevice
from time import sleep

app = Flask(__name__)

led = LED(17)
buzzer = PWMOutputDevice(14)

notes = {
	"C4": 261.63,
	"D4": 293.66,
	"E4": 329.63,
	"F4": 349.23,
	"G4": 392.00,
	"A4": 440.00,
	"B4": 493.88,
	"C5": 523.25
}

scale = ["C4", "D4", "E4", "F4", "G4", "A4", "B4", "C5"]

@app.route("/")
def index():
		state = "ON" if led.is_lit else "OFF"
		return render_template("index.html", state=state)

@app.route("/led/on", methods=["POST"])
def led_on():
	led.on()
	return redirect(url_for("index"))

@app.route("/led/off", methods=["POST"])
def led_off():
	led.off()
	return redirect(url_for("index"))

@app.route("/buzzer", methods=["POST"])
def buzzer_on():
	for note in scale:
		freq = notes[note]
		buzzer.frequency = freq
		buzzer.value = 0.5
		sleep(0.5)

		buzzer.off()
		sleep(0.1)
	return redirect(url_for("index"))

if __name__ == "__main__":
	try:
		app.run(host="0.0.0.0", port=5000, use_reloader=False)
	finally:
		led.off()
		led.close()
		buzzer.close()
