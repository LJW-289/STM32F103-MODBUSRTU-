import serial
import time

# 改成你的串口号和波特率
ser = serial.Serial('COM6', 115200, timeout=0.5)

# 发送你给的测试命令：0E 03 00 00 00 04 44 F6
cmd = bytes.fromhex('0E 03 00 00 00 04 44 F6')
ser.write(cmd)
time.sleep(0.2)

# 读取回复
resp = ser.read(13)  # 正确回复应该是13个字节
print(f"收到数据：{resp.hex()}")

ser.close()