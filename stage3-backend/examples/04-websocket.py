"""
WebSocket通信示例
展示如何实现实时双向通信
"""

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from typing import List
import json
from datetime import datetime

# 创建FastAPI应用
app = FastAPI(title="WebSocket Chat Example")

# 管理WebSocket连接
class ConnectionManager:
    def __init__(self):
        # 存储活动连接
        self.active_connections: List[WebSocket] = []
    
    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
    
    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)
    
    async def broadcast(self, message: dict):
        """向所有连接的客户端广播消息"""
        for connection in self.active_connections:
            await connection.send_json(message)
    
    async def send_personal_message(self, message: dict, websocket: WebSocket):
        """向特定客户端发送消息"""
        await websocket.send_json(message)

# 创建连接管理器实例
manager = ConnectionManager()

# 消息类型定义
class MessageType:
    CHAT = "chat"
    JOIN = "join"
    LEAVE = "leave"
    SYSTEM = "system"

# API路由
@app.get("/")
async def root():
    """根路径"""
    return {
        "message": "Welcome to WebSocket Chat Example",
        "instructions": "Connect to /ws for WebSocket communication"
    }

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket端点"""
    # 接受连接
    await manager.connect(websocket)
    
    # 获取客户端ID（使用连接对象的内存地址作为临时ID）
    client_id = id(websocket)
    client_name = f"User_{client_id % 1000}"
    
    try:
        # 广播新用户加入消息
        join_message = {
            "type": MessageType.JOIN,
            "sender": "System",
            "content": f"{client_name} has joined the chat",
            "timestamp": datetime.now().isoformat()
        }
        await manager.broadcast(join_message)
        
        # 向新连接的客户端发送欢迎消息
        welcome_message = {
            "type": MessageType.SYSTEM,
            "sender": "System",
            "content": f"Welcome {client_name}! You're connected to the chat.",
            "timestamp": datetime.now().isoformat()
        }
        await manager.send_personal_message(welcome_message, websocket)
        
        # 持续监听消息
        while True:
            # 接收消息
            data = await websocket.receive_json()
            
            # 处理接收到的消息
            if "content" in data:
                # 构造聊天消息
                chat_message = {
                    "type": MessageType.CHAT,
                    "sender": client_name,
                    "content": data["content"],
                    "timestamp": datetime.now().isoformat()
                }
                
                # 广播消息给所有客户端
                await manager.broadcast(chat_message)
    
    except WebSocketDisconnect:
        # 处理客户端断开连接
        manager.disconnect(websocket)
        
        # 广播用户离开消息
        leave_message = {
            "type": MessageType.LEAVE,
            "sender": "System",
            "content": f"{client_name} has left the chat",
            "timestamp": datetime.now().isoformat()
        }
        await manager.broadcast(leave_message)

# 健康检查端点
@app.get("/health")
async def health_check():
    """健康检查"""
    return {
        "status": "healthy",
        "active_connections": len(manager.active_connections),
        "timestamp": datetime.now().isoformat()
    }

# 运行应用
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
