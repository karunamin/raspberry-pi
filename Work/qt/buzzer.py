import sys
import time
import select
from gpiozero import DigitalOutputDevice, PWMOutputDevice

# 하드웨어 초기화
pins = [DigitalOutputDevice(5), DigitalOutputDevice(6), DigitalOutputDevice(13), DigitalOutputDevice(19)]
SEQ = [[1,0,0,0], [1,1,0,0], [0,1,0,0], [0,1,1,0], [0,0,1,0], [0,0,1,1], [0,0,0,1], [1,0,0,1]]
BUZZER = PWMOutputDevice(18)

current_direction = 0
current_delay = 0.05
seq_index = 0
loop_count = 0
last_msg = None # 루프 밖에서 초기화

def update_hw(d, v):
    global current_direction, current_delay
    
    if d == 0 or v < 50: # 정지 조건
        BUZZER.value = 0
        current_direction = 0
        current_delay = 0.05
        for p in pins: p.off()
    else:
        current_direction = d
        speed = v
        # 부저 음정: 다이얼 2000 기준 최대 약 1000Hz
        BUZZER.frequency = 200 + (speed * 0.4)
        BUZZER.value = 0.02 
        
        # 모터 속도: 10 / (2000 + 140) = 약 0.004s
        current_delay = max(0.01, 5 / (speed + 200))

import os
import fcntl

# 루프 시작 전에 stdin을 Non-blocking(비차단) 모드로 설정
fd = sys.stdin.fileno()
fl = fcntl.fcntl(fd, fcntl.F_GETFL)
fcntl.fcntl(fd, fcntl.F_SETFL, fl | os.O_NONBLOCK)

try:
    while True:
        loop_count += 1
        
        if loop_count % 5 == 0:
            try:
                # 쌓여있는 모든 데이터를 한꺼번에 읽음
                input_data = sys.stdin.read() 
                if input_data:
                    # 줄바꿈으로 나누고, 비어있지 않은 줄들만 필터링
                    lines = [line for line in input_data.split('\n') if line.strip()]
                    if lines:
                        # 맨 마지막(가장 최신) 명령만 가져옴
                        last_line = lines[-1]
                        vals = last_line.split()
                        if len(vals) == 2:
                            d, v = int(vals[0]), int(vals[1])
                            if d == 0 and v == 0:
                                break
                            update_hw(d, v)
            except EOFError:
                break
            except Exception:
                # 읽을 데이터가 없을 때 발생하는 오류(EAGAIN) 무시
                pass

        # 모터 제어 부분...

        # 2. 모터 제어 동작
        if current_direction != 0:
            s = SEQ[seq_index]
            for i in range(4):
                if s[i]: pins[i].on()
                else: pins[i].off()
            
            time.sleep(current_delay)
            
            step = 1 if current_direction == 1 else -1
            seq_index = (seq_index + step) % 8
        else:
            # 정지 시 출력 OFF
            for p in pins: p.off()
            BUZZER.value = 0
            time.sleep(0.005)

except Exception as e:
    print(f"Error: {e}", file=sys.stderr)
finally:
    # 1. 모든 출력을 물리적으로 먼저 끄기
    try:
        for p in pins:
            p.off()
        BUZZER.value = 0
        time.sleep(0.1) # 하드웨어가 꺼질 시간을 아주 잠깐 줌
    except:
        pass

    # 2. 그 다음 객체 닫기
    for p in pins:
        try: p.close()
        except: pass
    try:
        BUZZER.close()
    except:
        pass
    
    # 3. 마지막에 강제 종료 (시스템에 프로세스 종료를 확실히 알림)
    os._exit(0)
