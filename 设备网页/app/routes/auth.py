# -*- coding: utf-8 -*-
"""
认证路由：登录、登出（新增失败次数锁定）
"""
from flask import Blueprint, render_template, request, redirect, url_for, session
import config
import time

# 创建蓝图
auth_bp = Blueprint('auth', __name__)

# 登录页面（GET）
@auth_bp.route('/')
@auth_bp.route('/login')
def login():
    return render_template('login.html')

# 登录提交（POST）
@auth_bp.route('/login', methods=['POST'])
def login_post():
    username = request.form.get('username')
    password = request.form.get('password')
    
    # 初始化会话数据
    if 'login_attempts' not in session:
        session['login_attempts'] = 0
    if 'lock_until' not in session:
        session['lock_until'] = 0

    # 判断是否锁定
    now = int(time.time())
    if session['lock_until'] > now:
        remain = session['lock_until'] - now
        return render_template('login.html', error=f"登录失败过多，锁定{remain//60}分{remain%60}秒")

    # 验证账号密码
    if username == config.DEFAULT_USERNAME and password == config.DEFAULT_PASSWORD:
        # 登录成功：重置次数
        session['login_attempts'] = 0
        session['username'] = username
        return redirect(url_for('main.index'))
    
    # 登录失败：计数+锁定
    session['login_attempts'] += 1
    if session['login_attempts'] >= 3:
        session['lock_until'] = now + 300  # 锁定5分钟
        return render_template('login.html', error="连续失败3次，已锁定5分钟！")
    
    return render_template('login.html', error=f"账号密码错误！已失败{session['login_attempts']}/3次")

# 登出
@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('auth.login'))