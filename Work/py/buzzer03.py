from gpiozero import PWMOutputDevice
import time

buzzer = PWMOutputDevice(21)

key_to_freq = {
    "a": 261.63,
    "s": 293.66,
    "d": 329.63,
    "f": 349.23,
    "g": 392.00,
    "h": 440.00,
    "j": 493.88,
    "k": 523.25
}

print("키 입력: a s d f g h j k (Ctrl+C 종료)")

try:
    while True:
        key = input("> ")   # 🔥 이게 핵심 (Ctrl+C 완벽 지원)

        if key in key_to_freq:
            buzzer.frequency = key_to_freq[key]
            buzzer.value = 0.5
        else:
            buzzer.off()

except KeyboardInterrupt:
    print("\n종료됨")

finally:
    buzzer.off()
    buzzer.close()
