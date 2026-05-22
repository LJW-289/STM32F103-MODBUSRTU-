# -*- coding: utf-8 -*-
"""
路由模块统一导出
"""
from app.routes.auth import auth_bp
from app.routes.main import main_bp
from app.routes.task import task_bp

__all__ = ['auth_bp', 'main_bp', 'task_bp']