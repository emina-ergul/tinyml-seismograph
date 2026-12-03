import serial
import time

PORT = "COM4"

ser = serial.Serial(PORT, timeout=2)
print(f"{ser.name} open")

time_rn = time.time()
dur = 10
count = 0
while time.time() - time_rn < dur:
    
    line = ser.readline().decode('utf-8').strip()
    print(line)
    count += 1

print(count)
ser.close()