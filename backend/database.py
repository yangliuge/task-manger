"""
数据库模块 - 负责 SQLite 数据库的连接和操作
"""
import sqlite3
import os
import sys
from datetime import datetime, date
from typing import List, Optional

# 获取数据库文件路径
# 打包模式：exe 同目录
# 开发模式：项目根目录
if getattr(sys, 'frozen', False):
    # 打包后的 exe 运行环境
    BASE_DIR = os.path.dirname(sys.executable)
else:
    # 开发模式
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    BASE_DIR = os.path.dirname(BASE_DIR)  # backend/ 的上一级

DB_PATH = os.path.join(BASE_DIR, "tasks.db")


def get_db_connection():
    """
    获取数据库连接
    Returns:
        sqlite3.Connection: 数据库连接对象
    """
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_database():
    """
    初始化数据库，创建 tasks 表
    如果表不存在则创建
    """
    conn = get_db_connection()
    cursor = conn.cursor()

    # 创建 tasks 表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            result TEXT,
            is_urgent INTEGER DEFAULT 0,
            is_important INTEGER DEFAULT 0,
            is_completed INTEGER DEFAULT 0,
            task_date TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            completed_at TEXT
        )
    """)

    conn.commit()
    conn.close()


def create_task(title: str, description: Optional[str] = None,
                is_urgent: bool = False, is_important: bool = False,
                task_date: Optional[str] = None) -> int:
    """
    创建新任务

    Args:
        title: 任务标题（必填）
        description: 任务描述（可选）
        is_urgent: 是否加急
        is_important: 是否重要
        task_date: 任务日期，默认为今天

    Returns:
        int: 新创建的任务 ID
    """
    if task_date is None:
        task_date = date.today().isoformat()

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO tasks (title, description, is_urgent, is_important, task_date)
        VALUES (?, ?, ?, ?, ?)
    """, (title, description, int(is_urgent), int(is_important), task_date))

    task_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return task_id


def get_tasks_by_date(task_date: str, include_completed: bool = False) -> List[dict]:
    """
    获取指定日期的任务列表

    Args:
        task_date: 任务日期 (YYYY-MM-DD 格式)
        include_completed: 是否包含已完成的任务

    Returns:
        List[dict]: 任务列表
    """
    conn = get_db_connection()
    cursor = conn.cursor()

    if include_completed:
        cursor.execute("""
            SELECT * FROM tasks
            WHERE task_date = ?
            ORDER BY
                is_urgent DESC,
                is_important DESC,
                created_at ASC
        """, (task_date,))
    else:
        cursor.execute("""
            SELECT * FROM tasks
            WHERE task_date = ? AND is_completed = 0
            ORDER BY
                is_urgent DESC,
                is_important DESC,
                created_at ASC
        """, (task_date,))

    rows = cursor.fetchall()
    conn.close()

    # 转换为字典列表
    tasks = []
    for row in rows:
        tasks.append({
            "id": row["id"],
            "title": row["title"],
            "description": row["description"],
            "result": row["result"],
            "is_urgent": bool(row["is_urgent"]),
            "is_important": bool(row["is_important"]),
            "is_completed": bool(row["is_completed"]),
            "task_date": row["task_date"],
            "created_at": row["created_at"],
            "completed_at": row["completed_at"]
        })

    return tasks


def get_yesterday_incomplete_tasks() -> List[dict]:
    """
    获取昨日未完成的任务

    Returns:
        List[dict]: 未完成的任务列表
    """
    yesterday = (date.today() - __import__('datetime').timedelta(days=1)).isoformat()

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM tasks
        WHERE task_date = ? AND is_completed = 0
        ORDER BY
            is_urgent DESC,
            is_important DESC,
            created_at ASC
    """, (yesterday,))

    rows = cursor.fetchall()
    conn.close()

    tasks = []
    for row in rows:
        tasks.append({
            "id": row["id"],
            "title": row["title"],
            "description": row["description"],
            "result": row["result"],
            "is_urgent": bool(row["is_urgent"]),
            "is_important": bool(row["is_important"]),
            "is_completed": bool(row["is_completed"]),
            "task_date": row["task_date"],
            "created_at": row["created_at"],
            "completed_at": row["completed_at"]
        })

    return tasks


def get_task_by_id(task_id: int) -> Optional[dict]:
    """
    根据 ID 获取任务

    Args:
        task_id: 任务 ID

    Returns:
        Optional[dict]: 任务详情，不存在返回 None
    """
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    row = cursor.fetchone()
    conn.close()

    if row is None:
        return None

    return {
        "id": row["id"],
        "title": row["title"],
        "description": row["description"],
        "result": row["result"],
        "is_urgent": bool(row["is_urgent"]),
        "is_important": bool(row["is_important"]),
        "is_completed": bool(row["is_completed"]),
        "task_date": row["task_date"],
        "created_at": row["created_at"],
        "completed_at": row["completed_at"]
    }


def update_task(task_id: int, **kwargs) -> bool:
    """
    更新任务

    Args:
        task_id: 任务 ID
        **kwargs: 要更新的字段

    Returns:
        bool: 是否更新成功
    """
    # 允许更新的字段
    allowed_fields = ["title", "description", "result", "is_urgent", "is_important", "is_completed"]

    # 过滤有效字段
    update_data = {}
    for key, value in kwargs.items():
        if key in allowed_fields:
            if isinstance(value, bool):
                update_data[key] = int(value)
            else:
                update_data[key] = value

    # 如果标记为完成，添加完成时间
    if kwargs.get("is_completed") is True:
        update_data["completed_at"] = datetime.now().isoformat()

    if not update_data:
        return False

    conn = get_db_connection()
    cursor = conn.cursor()

    set_clause = ", ".join([f"{key} = ?" for key in update_data.keys()])
    values = list(update_data.values())
    values.append(task_id)

    cursor.execute(f"UPDATE tasks SET {set_clause} WHERE id = ?", values)

    success = cursor.rowcount > 0
    conn.commit()
    conn.close()

    return success


def delete_task(task_id: int) -> bool:
    """
    删除任务

    Args:
        task_id: 任务 ID

    Returns:
        bool: 是否删除成功
    """
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

    success = cursor.rowcount > 0
    conn.commit()
    conn.close()

    return success


def carry_over_task(task_id: int, new_date: Optional[str] = None) -> bool:
    """
    将任务延期到新日期（启用到今天）

    Args:
        task_id: 任务 ID
        new_date: 新日期，默认为今天

    Returns:
        bool: 是否操作成功
    """
    if new_date is None:
        new_date = date.today().isoformat()

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE tasks
        SET task_date = ?, is_completed = 0, completed_at = NULL
        WHERE id = ?
    """, (new_date, task_id))

    success = cursor.rowcount > 0
    conn.commit()
    conn.close()

    return success


# 初始化数据库
init_database()