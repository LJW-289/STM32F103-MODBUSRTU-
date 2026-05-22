# -*- coding: utf-8 -*-
"""
项目配置文件
"""
import os
# 自动获取项目根目录（核心修复！）
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Flask核心配置
SECRET_KEY = "local_flask_device_monitor_123456"
DEBUG = True
HOST = "0.0.0.0"  # 允许所有地址访问
PORT = 5000       # 保持和你项目一致的端口

# 🔥 修复：绝对路径，Flask一定能找到文件
STATIC_FOLDER = os.path.join(BASE_DIR, "static")
TEMPLATES_FOLDER = os.path.join(BASE_DIR, "app", "templates")

# 本地数据存储路径
LOGS_DIR = os.path.join(BASE_DIR, "logs")
BACKUPS_DIR = os.path.join(BASE_DIR, "backups")

# 登录账号密码
DEFAULT_USERNAME = "123456"
DEFAULT_PASSWORD = "123"