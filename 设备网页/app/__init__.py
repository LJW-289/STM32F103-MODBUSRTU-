# -*- coding: utf-8 -*-
"""
Flask应用初始化文件
"""
from flask import Flask
import os
import config

def create_app():
    # 创建Flask应用实例
    app = Flask(
        __name__,
        static_folder=config.STATIC_FOLDER,
        template_folder=config.TEMPLATES_FOLDER
    )
    
    # 加载配置
    app.config.from_object(config)
    
    # 自动创建必要文件夹
    for dir_path in [config.LOGS_DIR, config.BACKUPS_DIR]:
        if not os.path.exists(dir_path):
            os.makedirs(dir_path)
    
    # 注册路由蓝图（核心！）
    from app.routes import auth_bp, main_bp, task_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(task_bp)
    
    return app