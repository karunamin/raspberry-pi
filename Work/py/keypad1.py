from gpiozero import PWMOutputDevice, LED
from RPLCD.i2c import CharLCD
from gpiozero import DigitalOutputDevice, Button
from time import sleep

IN1 = DigitalOutputDevice(25)
IN2 = DigitalOutputDevice(8)
IN3 = DigitalOutputDevice(7)
IN4 = DigitalOutputDevice(1)

led = LED(24, active_high=False)
buzzer = PWMOutputDevice(23)
pins = [IN1, IN2, IN3, IN4]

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

lcd = CharLCD(
	i2c_expander='PCF8574',
	address = 0x27,
	port = 1,
	cols = 16,
	rows = 2,
	charmap = 'A00'
)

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

melody = [ "C4", "E4", "G4", "C5"]
wrong_melody = ["C5", "C5", "C5"]



KEYS = [
	['1','2','3','A'],
	['4','5','6','B'],
	['7','8','9','C'],
	['*','0','#','D']
]

COL_PINS = [19,20,26,21]    # in 3,2,1,0
ROW_PINS = [16,13,12,6]     # out 0,1,2,3

rows = [DigitalOutputDevice(pin, active_high=True, initial_value=False)
		for pin in ROW_PINS]

cols = [Button(pin, pull_up=False)
		for pin in COL_PINS]

print("Press your password")
text = ""
password = "1234"
change = "ABCD"

def scan_keypad():
	for row_index, row in enumerate(rows):
		for r in rows:
			r.off()
		row.on()
		sleep(0.01)
		for col_index, col in enumerate(cols):
			if col.is_pressed:
				return KEYS[row_index][col_index]
	return None

def step(delay=0.002):
	for seq in SEQ:
		for pin, val in zip(pins, seq):
			if val:
				pin.on()
			else:
				pin.off()
		sleep(delay)

def step_reverse(delay=0.002):
	for seq in reversed(SEQ):
		for pin, val in zip(pins, seq):
			if val:
				pin.on()
			else:
				pin.off()
		sleep(delay)

try:
	lcd.clear()
	last_key = None
	lcd.write_string("Enter PW:")

	while True:
		key =scan_keypad()

		if key is not None and key != last_key:

			if key == '*':
				text = ""
				lcd.clear()
				lcd.write_string("Enter PW:")
			elif key == '#':
				lcd.clear()
				if text == password:
					lcd.write_string("open")
					led.on()
					for _ in range(128):
						step()
					for note_name in melody:
						freq = notes[note_name]

						buzzer.frequency = freq
						buzzer.value = 0.5
						sleep(0.5)

						buzzer.off()
						sleep(0.1)
					sleep(1)
					led.off()
					for _ in range(128):
						step_reverse()
					
				elif text == change:
					lcd.clear()
					lcd.write_string("change Password")
					text = ""
					changing = True
					last_key = None
					sleep(1)
					while changing:
						
							new_key = scan_keypad()
							
							if new_key is not None and new_key != last_key:
								
								if new_key == '#':
									password = text
									lcd.clear()
									lcd.write_string("Changed")
									sleep(1)
									changing = False
									
								elif new_key == '*':
									changing = False
								else:
									if len(text) < 16 and new_key not in ['#', '*']:
										text += new_key
										lcd.cursor_pos = (1, 0)
										lcd.write_string("                ")
										lcd.cursor_pos = (1, 0)
										lcd.write_string(text)
								last_key = new_key
							elif new_key is None:
								last_key = None
							sleep(0.05)
					text = ""
					lcd.clear()
					lcd.write_string("Enter PW:")
					
				else:
					lcd.write_string("fail")
					for note_name in wrong_melody:
						freq = notes[note_name]

						buzzer.frequency = freq
						buzzer.value = 0.6
						led.on()
						sleep(0.1)

						buzzer.off()
						led.off()
						sleep(0.1)

				sleep(1)
				text = ""
				lcd.clear()
				lcd.write_string("Enter PW:")

			elif len(text) >= 16:
				pass

			else:
				if len(text) < 16:
					text += key
					lcd.clear()
					lcd.write_string("Enter PW:")
					lcd.cursor_pos = (1, 0)
					lcd.write_string(text)

			last_key = key

		if key is None:
			last_key = None

		sleep(0.05)

except KeyboardInterrupt:
	print("Exit")

finally:
	for pin in pins:
		pin.off()
	lcd.clear()
	lcd.close(clear=True)
	for r in rows:
		r.off()
	buzzer.close()
