# -*- coding: utf-8 -*-
"""
项目主入口
启动命令：python project.py
访问地址：http://127.0.0.1:5000
"""
from app import create_app

# 创建应用
app = create_app()

if __name__ == '__main__':
    import config
    print("=" * 50)
    print("✅ 设备监控应用启动成功！")
    print(f"🌐 访问地址：http://{config.HOST}:{config.PORT}")
    print("=" * 50)
    app.run(host=config.HOST, port=config.PORT, debug=config.DEBUG)