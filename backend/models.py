"""
数据模型 - 定义 API 请求和响应的数据结构
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class TaskBase(BaseModel):
    """任务基础模型"""
    title: str = Field(..., description="任务标题")
    description: Optional[str] = Field(None, description="任务描述")
    is_urgent: bool = Field(False, description="是否加急")
    is_important: bool = Field(False, description="是否重要")


class TaskCreate(TaskBase):
    """创建任务请求模型"""
    task_date: Optional[str] = Field(None, description="任务日期，默认为今天")


class TaskUpdate(BaseModel):
    """更新任务请求模型"""
    title: Optional[str] = Field(None, description="任务标题")
    description: Optional[str] = Field(None, description="任务描述")
    result: Optional[str] = Field(None, description="完成结果")
    is_urgent: Optional[bool] = Field(None, description="是否加急")
    is_important: Optional[bool] = Field(None, description="是否重要")
    is_completed: Optional[bool] = Field(None, description="是否完成")


class TaskResponse(BaseModel):
    """任务响应模型"""
    id: int
    title: str
    description: Optional[str]
    result: Optional[str]
    is_urgent: bool
    is_important: bool
    is_completed: bool
    task_date: str
    created_at: str
    completed_at: Optional[str]

    class Config:
        from_attributes = True