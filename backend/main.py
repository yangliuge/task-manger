"""
FastAPI 后端 - 任务管理应用 API
提供 RESTful 接口供前端调用
支持嵌入的静态文件服务
"""
import os
import sys
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, HTMLResponse
from typing import List
from datetime import date, timedelta

from database import (
    create_task,
    get_tasks_by_date,
    get_task_by_id,
    update_task,
    delete_task,
    get_yesterday_incomplete_tasks,
    carry_over_task
)
from models import TaskCreate, TaskUpdate, TaskResponse

# 确定静态文件路径
# 开发模式：backend/static
# 打包模式：exe 内嵌的 static 文件夹 (sys._MEIPASS)
if getattr(sys, 'frozen', False):
    # 打包后的 exe 运行环境
    # PyInstaller 会将资源解压到临时目录 sys._MEIPASS
    STATIC_DIR = os.path.join(sys._MEIPASS, "static")
    BASE_DIR = os.path.dirname(sys.executable)
else:
    # 开发模式
    PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    STATIC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")
    BASE_DIR = PROJECT_ROOT

# 检查静态文件是否存在
STATIC_EXISTS = os.path.isdir(STATIC_DIR)

# 创建 FastAPI 应用
app = FastAPI(
    title="任务管理 API",
    description="任务管理桌面应用的后端服务",
    version="1.0.0"
)

# 配置 CORS，允许本地前端访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 挂载静态文件（如果存在）
if STATIC_EXISTS:
    # 挂载 assets 目录（Vite 构建的 JS/CSS 文件）
    assets_dir = os.path.join(STATIC_DIR, "assets")
    if os.path.isdir(assets_dir):
        app.mount("/assets", StaticFiles(directory=assets_dir), name="assets")
    # 挂载 static 目录
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


# ========== 页面路由 ==========

@app.get("/")
async def root():
    """根路径 - 返回前端页面或 API 信息"""
    index_path = os.path.join(STATIC_DIR, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    else:
        # 静态文件不存在，返回 API 信息
        return {
            "message": "任务管理 API",
            "version": "1.0.0",
            "status": "running",
            "static_files": STATIC_EXISTS,
            "static_dir": STATIC_DIR
        }


# ========== API 路由 ==========

@app.get("/api/tasks", response_model=List[TaskResponse])
async def get_tasks(include_completed: bool = False):
    """
    获取当天任务列表

    Query Parameters:
        include_completed: 是否包含已完成的任务

    Returns:
        List[TaskResponse]: 任务列表
    """
    today = date.today().isoformat()
    return get_tasks_by_date(today, include_completed)


@app.get("/api/tasks/date/{task_date}", response_model=List[TaskResponse])
async def get_tasks_by_date_endpoint(task_date: str, include_completed: bool = False):
    """
    获取指定日期的任务列表

    Path Parameters:
        task_date: 任务日期 (YYYY-MM-DD)

    Query Parameters:
        include_completed: 是否包含已完成的任务

    Returns:
        List[TaskResponse]: 任务列表
    """
    return get_tasks_by_date(task_date, include_completed)


@app.get("/api/tasks/yesterday", response_model=List[TaskResponse])
async def get_yesterday_tasks():
    """
    获取昨日未完成的任务

    Returns:
        List[TaskResponse]: 未完成的任务列表
    """
    return get_yesterday_incomplete_tasks()


@app.get("/api/tasks/{task_id}", response_model=TaskResponse)
async def get_task(task_id: int):
    """
    获取单个任务详情

    Path Parameters:
        task_id: 任务 ID

    Returns:
        TaskResponse: 任务详情
    """
    task = get_task_by_id(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="任务不存在")
    return task


@app.post("/api/tasks", response_model=TaskResponse, status_code=201)
async def create_task_endpoint(task: TaskCreate):
    """
    创建新任务

    Request Body:
        TaskCreate: 任务创建模型

    Returns:
        TaskResponse: 创建的任务详情
    """
    task_id = create_task(
        title=task.title,
        description=task.description,
        is_urgent=task.is_urgent,
        is_important=task.is_important,
        task_date=task.task_date
    )

    created_task = get_task_by_id(task_id)
    return created_task


@app.put("/api/tasks/{task_id}", response_model=TaskResponse)
async def update_task_endpoint(task_id: int, task_update: TaskUpdate):
    """
    更新任务

    Path Parameters:
        task_id: 任务 ID

    Request Body:
        TaskUpdate: 任务更新模型

    Returns:
        TaskResponse: 更新后的任务详情
    """
    existing_task = get_task_by_id(task_id)
    if existing_task is None:
        raise HTTPException(status_code=404, detail="任务不存在")

    # 准备更新数据
    update_data = task_update.model_dump(exclude_unset=True)

    # 执行更新
    success = update_task(task_id, **update_data)
    if not success:
        raise HTTPException(status_code=500, detail="更新失败")

    return get_task_by_id(task_id)


@app.delete("/api/tasks/{task_id}")
async def delete_task_endpoint(task_id: int):
    """
    删除任务

    Path Parameters:
        task_id: 任务 ID

    Returns:
        dict: 删除结果
    """
    existing_task = get_task_by_id(task_id)
    if existing_task is None:
        raise HTTPException(status_code=404, detail="任务不存在")

    success = delete_task(task_id)
    if not success:
        raise HTTPException(status_code=500, detail="删除失败")

    return {"message": "删除成功", "task_id": task_id}


@app.post("/api/tasks/{task_id}/carry-over", response_model=TaskResponse)
async def carry_over_task_endpoint(task_id: int, new_date: str = None):
    """
    将任务延期到新日期（启用到今天）

    Path Parameters:
        task_id: 任务 ID

    Query Parameters:
        new_date: 新日期（可选，默认为今天）

    Returns:
        TaskResponse: 更新后的任务详情
    """
    existing_task = get_task_by_id(task_id)
    if existing_task is None:
        raise HTTPException(status_code=404, detail="任务不存在")

    success = carry_over_task(task_id, new_date)
    if not success:
        raise HTTPException(status_code=500, detail="操作失败")

    return get_task_by_id(task_id)


if __name__ == "__main__":
    import uvicorn

    # 打印启动信息
    print("=" * 50)
    print("任务管理应用")
    print("=" * 50)
    print(f"静态文件目录: {STATIC_DIR}")
    print(f"静态文件存在: {STATIC_EXISTS}")
    print(f"数据库路径: {os.path.join(BASE_DIR, 'tasks.db')}")
    print("=" * 50)
    print("\n启动服务器: http://127.0.0.1:51380")
    print("API 文档: http://127.0.0.1:51380/docs")
    print("=" * 50)

    # 运行服务器
    uvicorn.run(app, host="127.0.0.1", port=51380)