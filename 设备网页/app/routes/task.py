# -*- coding: utf-8 -*-
"""
任务日志路由
"""
from flask import Blueprint, render_template, session, redirect, url_for

# 创建蓝图
task_bp = Blueprint('task', __name__)

# 任务日志页面
@task_bp.route('/task-log')
def task_log():
    # 登录校验
    if 'username' not in session:
        return redirect(url_for('auth.login'))
    return render_template('task_log.html')
    # 任务统计页面
@task_bp.route('/task-stats')
def task_stats():
    if 'username' not in session:
        return redirect(url_for('auth.login'))
    return render_template('task_stats.html')