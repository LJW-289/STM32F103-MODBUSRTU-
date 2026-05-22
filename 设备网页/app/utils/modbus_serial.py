# -*- coding: utf-8 -*-
import serial
import time
import threading

class ModbusSerial:
    def __init__(self):
        self.ser = None
        self.port = "COM6"
        self.baudrate = 115200
        self.lock = threading.Lock()

    def open_serial(self, port, baudrate):
        try:
            if self.ser and self.ser.is_open:
                self.ser.close()
            self.ser = serial.Serial(
                port=port,
                baudrate=baudrate,
                bytesize=8,
                parity='N',
                stopbits=1,
                timeout=1.0
            )
            self.ser.reset_input_buffer()
            self.ser.reset_output_buffer()
            return True
        except Exception as e:
            print("串口异常：", e)
            return False

    def calc_crc16(self, data):
        crc = 0xFFFF
        poly = 0xA001
        for b in data:
            crc ^= b
            for _ in range(8):
                if crc & 0x01:
                    crc = (crc >> 1) ^ poly
                else:
                    crc >>= 1
        return bytes([crc & 0xFF, (crc >> 8) & 0xFF])

    # 稳定读取函数：清空缓冲区 + 锁 + 标准延时
    def read(self, slave_addr):
        with self.lock:
            if not self.ser or not self.ser.is_open:
                return None
            try:
                # 清空收发缓冲区（防丢包核心）
                self.ser.reset_input_buffer()
                self.ser.reset_output_buffer()
                
                send_buf = bytearray([slave_addr, 0x03, 0x00, 0x00, 0x00, 0x04])
                send_buf.extend(self.calc_crc16(send_buf))
                
                self.ser.write(send_buf)
                time.sleep(0.5)  # 硬件稳定响应时间
                
                recv_buf = self.ser.read(13)
                if len(recv_buf) != 13:
                    return None

                reg1 = (recv_buf[3] << 8) | recv_buf[4]
                reg2 = (recv_buf[5] << 8) | recv_buf[6]
                reg3 = (recv_buf[7] << 8) | recv_buf[8]
                reg4 = (recv_buf[9] << 8) | recv_buf[10]
                return [reg1, reg2, reg3, reg4]
            except Exception as e:
                print("读取失败：", e)
                return None

modbus = ModbusSerial()
