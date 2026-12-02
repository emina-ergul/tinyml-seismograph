import serial

PORT = "COM4"

ser = serial.Serial(PORT, timeout=2)
print(f"{ser.name} open")

for _ in range(20):
    line = ser.readline()
    print(line)

ser.close()