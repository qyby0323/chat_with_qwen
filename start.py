#!/usr/bin/env python
# -*-coding:utf-8-*-
# file:start.py.py
# author:焦文韬
# datetime:2025/12/29 14:42
# $software:PyCharm

# 导入Flask框架相关功能：Flask核心、请求处理、JSON响应、静态文件服务
from flask import Flask, request, jsonify, send_from_directory
# 导入requests库用于向Qwen API发送HTTP请求
import requests

# 创建Flask应用实例，指定静态文件夹为views目录
app = Flask(__name__, static_folder='views', static_url_path='')

# 替换成你的 Qwen API Key
# 注意：请勿把真实 Key 提交到公开仓库，运行前改成你自己的 Key
QWEN_API_KEY = 'sk-xxxxxxxxxxxxxxxxxxxx'

# 阿里云DashScope API的国内节点地址
BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"

# 使用的模型名称（确保你的API Key有权限使用该模型）
MODEL_NAME = "qwen-long-latest"

# -------------------------------
# API Key 节点检测函数
# -------------------------------
# 用于在启动Flask应用前验证Qwen API Key的有效性
# 通过向API发送一个简单测试请求来检测API Key是否有效
# 这样可以在应用启动时提前发现问题
def check_qwen_key():
    # 构建测试请求的载荷，使用最简单的消息格式进行测试
    test_payload = {
        "model": MODEL_NAME,
        "messages": [{"role": "user", "content": "你好"}],
        "max_tokens": 10  # 限制返回token数量以节省成本
    }
    # 设置请求头，包含认证信息和内容类型
    headers = {
        "Authorization": f"Bearer {QWEN_API_KEY}",  # API认证头
        "Content-Type": "application/json"  # 指定内容类型为JSON
    }
    try:
        # 向Qwen API发送测试请求
        response = requests.post(f"{BASE_URL}/chat/completions",
                                 json=test_payload,
                                 headers=headers,
                                 timeout=10)  # 设置10秒超时
        if response.status_code == 200:
            print("[✅] Qwen API Key 校验成功，可以使用。")
        elif response.status_code == 401:
            print("[❌] Qwen API Key 无效或节点错误 (401 Unauthorized)。")
        else:
            print(f"[⚠️] Qwen API 返回状态码 {response.status_code}: {response.text}")
    except Exception as e:
        print(f"[❌] 检测 Qwen API Key 出错: {e}")

# -------------------------------
# Flask 路由
# -------------------------------
# 主页路由：返回前端HTML页面
# 当用户访问根路径（/）时，返回index.html文件
@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

# 问答API路由：处理用户提问并返回AI回答
# 接收POST请求，前端通过此接口向Qwen API发送问题并获取回答
@app.route('/api/ask', methods=['POST'])
def ask():
    # 从请求中获取JSON数据
    data = request.get_json()
    # 提取用户的问题内容，默认为空字符串
    question = data.get('question', '')

    # 验证问题是否为空，如果为空则返回错误信息
    if not question:
        return jsonify({'answer': '问题不能为空'}), 400

    # 设置向Qwen API发送请求的头部信息
    headers = {
        "Authorization": f"Bearer {QWEN_API_KEY}",  # API认证头
        "Content-Type": "application/json"  # 指定内容类型为JSON
    }

    # 构建向Qwen API发送的请求载荷
    payload = {
        "model": MODEL_NAME,  # 指定使用的模型
        "messages": [{"role": "user", "content": question}]  # 用户的问题内容
    }

    try:
        # 向Qwen API发送请求
        response = requests.post(
            f"{BASE_URL}/chat/completions",  # API端点
            json=payload,  # 请求载荷
            headers=headers,  # 请求头部
            timeout=15  # 设置15秒超时
        )
        # 检查HTTP响应状态，如果非2xx则抛出异常
        response.raise_for_status()
        # 解析API返回的JSON数据
        data = response.json()
        # 从返回数据中提取AI的回答内容
        answer = data.get("choices", [{}])[0].get("message", {}).get("content", "")
        # 返回JSON格式的AI回答
        return jsonify({'answer': answer})
    except requests.exceptions.RequestException as e:
        # 打印详细返回信息
        error_text = response.text if 'response' in locals() else ''
        print("请求 Qwen API 错误:", e, error_text)
        # 发生错误时返回错误信息
        return jsonify({'answer': f"服务器错误: {e}"}), 500

# -------------------------------
# 启动 Flask 前先检测 Key
# -------------------------------
# 当直接运行此脚本时执行以下代码块
# 用于启动Flask开发服务器
if __name__ == '__main__':
    print("启动 Flask 服务器前，先检测 Qwen API Key...")
    # 在启动Flask服务器前先检测API Key的有效性
    check_qwen_key()
    # 启动Flask应用，开启调试模式并监听5000端口
    app.run(debug=True, port=5000)  # 在5000端口启动Flask服务器，启用调试模式