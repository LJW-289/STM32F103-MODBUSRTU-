# -*- coding: utf-8 -*-
"""
本地日志工具：读写系统日志文件
"""
import os
import time
import config

# 日志文件路径
LOG_FILE = config.LOGS_DIR + "/system.log"

# 写入日志
def write_log(content):
    try:
        t = time.strftime("%Y-%m-%d %H:%M:%S")
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"[{t}] {content}\n")
    except:
        pass

# 读取最新10条日志
def read_logs(limit=10):
    if not os.path.exists(LOG_FILE):
        return ["[系统] 应用启动成功"]
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()
    return [line.strip() for line in lines[-limit:] if line.strip()]