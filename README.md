# 💬 Chat with Qwen（基于 Flask + Qwen API 的聊天系统）

一个基于 **Flask + HTML / CSS / JavaScript** 实现的 Web 聊天应用，前端提供类似聊天软件的交互界面，后端通过 **阿里云 DashScope（Qwen 大模型，OpenAI Compatible 接口）** 实现与大语言模型的实时交互，支持多轮会话管理与历史对话切换。

本项目结构清晰、技术简单，适合作为 **课程设计 / 期末作业 / 学习 Flask 与大模型 API 调见示例项目**。

---

## 📌 项目概述与技术说明

这是一个基于Flask框架和阿里云Qwen API的聊天系统，主要包含以下几个部分：
- **后端服务**：使用Flask实现的Web服务器，负责处理前端请求并调用Qwen API
- **前端界面**：使用HTML/CSS/JavaScript实现的聊天界面，提供用户友好的交互体验
- **API集成**：通过阿里云DashScope平台的兼容OpenAI格式的API接口与Qwen大模型交互

## 📌 项目功能

- ✅ 基于 Qwen 大语言模型的智能问答
- ✅ Web 可视化聊天界面（气泡样式）
- ✅ 多会话管理（新建 / 切换历史对话）
- ✅ 前后端分离（Flask + 原生前端）
- ✅ 启动前自动校验 Qwen API Key
- ✅ Enter 发送消息，Shift + Enter 换行
- ✅ 消息时间戳显示

---

## 🗂️ 项目结构

```text
CHAT_WITH_QWEN
│
├─ README.md                # 项目说明文档
├─ requirements.txt         # Python 依赖列表
├─ start.py                 # Flask 后端启动文件
├─ __init__.py
│
├─ views                    # 前端页面目录
│   └─ index.html           # 聊天界面（HTML + CSS + JS）
│
└─ .idea                    # PyCharm / IDEA 项目配置（可忽略）
````

---

## 🧱 技术栈

### 后端

* Python 3.9+
* Flask 3.x
* Requests
* DashScope Qwen API（OpenAI Compatible）

### 前端

* HTML5
* CSS3
* 原生 JavaScript（无前端框架）

---

## 🚀 运行环境要求

* Python ≥ 3.9
* 已开通阿里云 DashScope 服务
* 有效的 Qwen API Key

---

## 📦 安装依赖

建议使用虚拟环境后安装依赖：

```bash
pip install -r requirements.txt
```

---

## 🔑 配置 Qwen API Key

在 `start.py` 中修改以下内容：

```python
QWEN_API_KEY = '你的_API_Key'
```

示例：

```python
QWEN_API_KEY = 'sk-xxxxxxxxxxxxxxxxxxxx'
```

⚠️ **注意事项：**

* 请勿将真实 API Key 上传至公开仓库
* 实际项目中建议通过环境变量读取

---

## ▶️ 启动项目

在项目根目录执行：

```bash
python start.py
```

终端输出示例：

```text
启动 Flask 服务器前，先检测 Qwen API Key...
[✅] Qwen API Key 校验成功，可以使用。
 * Running on http://127.0.0.1:5000
```

---

## 🌐 访问地址

浏览器访问：

```text
http://127.0.0.1:5000
```

即可进入 Qwen 聊天界面。

---

## 🖥️ 界面说明

### 左侧区域

* **新建对话**：创建新的聊天会话
* **历史对话列表**：支持切换不同会话

### 右侧区域

* 聊天内容显示区（用户 / AI 气泡）
* 输入框：

  * Enter：发送消息
  * Shift + Enter：换行输入

---

## 🔌 后端 API 说明

### 接口地址

```text
POST /api/ask
```

### 请求参数

```json
{
  "question": "什么是大语言模型？"
}
```

### 返回示例

```json
{
  "answer": "大语言模型是一种基于深度学习的自然语言处理模型……"
}
```

---

## 🧪 API Key 自动检测机制

项目在 Flask 启动前会自动调用一次 Qwen 接口，用于检测：

* API Key 是否有效
* DashScope 节点是否可访问
* 当前模型是否有调用权限

检测逻辑位于：

```python
check_qwen_key()
```

---

## ⚠️ 常见问题

### 1️⃣ 页面能打开但没有回复？

* 请检查 API Key 是否正确
* 确认模型名称 `qwen-long-latest` 有使用权限
* 查看终端输出是否存在 401 / 403 / 429 错误

---

### 2️⃣ 是否支持上下文连续对话？

当前版本为 **单轮请求**，如需上下文：

* 前端保存历史 messages
* 后端将 messages 数组一并发送给 Qwen API

---

## 🔮 可扩展方向（课程设计加分项）

* ⏳ 上下文多轮对话
* 💾 聊天记录持久化（文件 / 数据库）
* 🌊 流式输出（逐字回复）
* 🔐 API Key 环境变量化
* 🎨 Markdown / 代码高亮渲染
* 🐳 Docker 一键部署

---

## 👨‍💻 作者信息

* 作者：焦文韬
* 时间：2025 年 12 月
* 用途：课程设计 / 学习演示

---

## 📜 License

本项目仅用于学习与教学用途，请遵守阿里云 DashScope 与 Qwen 模型的相关使用协议。

```
```
