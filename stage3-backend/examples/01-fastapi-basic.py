"""
FastAPI基础示例
展示如何创建RESTful API
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

# 创建FastAPI应用
app = FastAPI(title="Todo API", version="1.0.0")

# 添加CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ===== 数据模型 =====
class TodoCreate(BaseModel):
    """创建Todo的数据模型"""
    title: str
    description: Optional[str] = None


class TodoUpdate(BaseModel):
    """更新Todo的数据模型"""
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None


class Todo(BaseModel):
    """Todo响应模型"""
    id: int
    title: str
    description: Optional[str]
    completed: bool
    created_at: datetime

    class Config:
        from_attributes = True


# ===== 内存存储（实际项目应使用数据库） =====
todos_db = []
next_id = 1


# ===== API路由 =====
@app.get("/")
async def root():
    """根路径"""
    return {"message": "Welcome to Todo API"}


@app.get("/todos", response_model=List[Todo])
async def get_todos(completed: Optional[bool] = None):
    """获取所有Todos"""
    if completed is not None:
        return [todo for todo in todos_db if todo["completed"] == completed]
    return todos_db


@app.get("/todos/{todo_id}", response_model=Todo)
async def get_todo(todo_id: int):
    """根据ID获取Todo"""
    todo = next((t for t in todos_db if t["id"] == todo_id), None)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo


@app.post("/todos", response_model=Todo, status_code=201)
async def create_todo(todo: TodoCreate):
    """创建新Todo"""
    global next_id
    new_todo = {
        "id": next_id,
        "title": todo.title,
        "description": todo.description,
        "completed": False,
        "created_at": datetime.now()
    }
    todos_db.append(new_todo)
    next_id += 1
    return new_todo


@app.put("/todos/{todo_id}", response_model=Todo)
async def update_todo(todo_id: int, todo_update: TodoUpdate):
    """更新Todo"""
    todo = next((t for t in todos_db if t["id"] == todo_id), None)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    if todo_update.title is not None:
        todo["title"] = todo_update.title
    if todo_update.description is not None:
        todo["description"] = todo_update.description
    if todo_update.completed is not None:
        todo["completed"] = todo_update.completed
    
    return todo


@app.delete("/todos/{todo_id}", status_code=204)
async def delete_todo(todo_id: int):
    """删除Todo"""
    global todos_db
    todo = next((t for t in todos_db if t["id"] == todo_id), None)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    todos_db = [t for t in todos_db if t["id"] != todo_id]
    return None


# ===== 依赖注入示例 =====
def get_db():
    """数据库依赖（示例）"""
    # 实际项目中返回数据库连接
    return {}


@app.get("/health")
async def health_check(db=Depends(get_db)):
    """健康检查"""
    return {"status": "healthy", "timestamp": datetime.now()}


# ===== 运行应用 =====
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

