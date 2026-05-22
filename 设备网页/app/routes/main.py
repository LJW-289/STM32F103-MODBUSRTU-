from app.utils.modbus_serial import modbus
# -*- coding: utf-8 -*-
"""
主界面路由：设备监控（日志持久化）
"""
from flask import Blueprint, render_template, session, redirect, url_for, request
from app.utils import read_logs, write_log

# 创建蓝图
main_bp = Blueprint('main', __name__)

# 设备监控首页
@main_bp.route('/main')
def index():
    if 'username' not in session:
        return redirect(url_for('auth.login'))
    
    # 读取本地日志
    logs = read_logs(10)
    # 写入启动日志
    write_log("用户进入设备监控页面")
    
    return render_template('main.html', logs=logs)
# 共享充电宝充电页面
@main_bp.route('/charge')
def charge():
    if 'username' not in session:
        return redirect(url_for('auth.login'))
    return render_template('charge.html')
# 串口配置页面
@main_bp.route('/serial')
def serial_page():
    if 'username' not in session:
        return redirect(url_for('auth.login'))
    return render_template('serial.html')

@main_bp.route('/api/serial-config', methods=['POST'])
def api_serial_config():
    data = request.get_json()
    port = data.get('port', 'COM6')
    baud = int(data.get('baudrate', 115200))
    ok = modbus.open_serial(port, baud)
    return {'success': ok}

@main_bp.route('/api/read-device', methods=['POST'])
def api_read_device():
    data = request.get_json()
    addr = int(data.get('addr', 1))
    data = modbus.read(addr)
    return {'success': data is not None, 'data': data}
