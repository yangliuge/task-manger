# 任务管理器

一个基于 Python + Vue 的桌面任务管理应用，可打包为单个 exe 文件运行。

## 功能特性

### 核心功能
- 新增/删除任务
- 任务优先级设置（加急、重要）
- 点击卡片标记完成，可选填完成结果
- 昨日未完成任务提示，可"启用到今天"

### 任务卡片颜色
根据优先级和紧急度自动显示不同颜色：

| 优先级 \ 紧急度 | 加急 | 不加急 |
|----------------|------|--------|
| 重要 | 红色 | 橙色 |
| 不重要 | 黄色 | 绿色 |

### 排序规则
任务按以下顺序排列：
1. 加急 + 重要（红色）
2. 加急 + 不重要（黄色）
3. 不加急 + 重要（橙色）
4. 不加急 + 不重要（绿色）

## 技术栈

- **后端**: FastAPI + SQLite
- **前端**: Vue 3 + Vite
- **打包**: PyInstaller
- **包管理**: uv (Python), npm (Node.js)

## 快速开始

### 直接运行 exe（推荐）

双击 `task-manager.exe` 即可运行，浏览器访问 http://127.0.0.1:51380

## 开发模式

### 环境要求
- Python 3.13+
- Node.js 18+

### 1. 安装依赖

```bash
# 后端依赖
cd backend
uv sync

# 前端依赖
cd ../frontend
npm install
```

### 2. 启动服务

```bash
# 终端1：启动后端
cd backend
.venv/Scripts/python main.py

# 终端2：启动前端
cd frontend
npm run dev
```

- 后端地址: http://127.0.0.1:51380
- 前端地址: http://localhost:5173
- API 文档: http://127.0.0.1:51380/docs

## 打包说明

### 完整打包流程

```bash
# 1. 构建前端
cd frontend
npm run build

# 2. 复制静态文件
cp -r dist/* ../backend/static/

# 3. 打包 exe
cd ../backend
uv add pyinstaller
.venv/Scripts/pyinstaller build.spec --noconfirm
```

打包完成后，exe 文件位于 `backend/dist/task-manager.exe`

### 输出文件

- `task-manager.exe` - 单文件可执行程序（约 15MB）
- 运行时会在同目录生成 `tasks.db` 数据库文件

## 项目结构

```
task-manager/
├── backend/
│   ├── main.py           # FastAPI 入口
│   ├── database.py       # SQLite 数据库操作
│   ├── models.py         # Pydantic 数据模型
│   ├── static/           # 前端静态文件
│   │   ├── index.html
│   │   └── assets/
│   ├── build.spec        # PyInstaller 配置
│   └── .venv/            # Python 虚拟环境
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── TaskCard.vue       # 任务卡片
│   │   │   ├── AddTask.vue        # 新增任务
│   │   │   ├── CompleteModal.vue  # 完成弹窗
│   │   │   ├── CompletedTask.vue  # 已完成任务
│   │   │   └── YesterdayPrompt.vue # 昨日任务提示
│   │   ├── App.vue
│   │   ├── main.js
│   │   └── style.css
│   ├── index.html
│   ├── vite.config.js
│   └── package.json
└── README.md
```

## API 接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/tasks | 获取当天任务 |
| GET | /api/tasks/yesterday | 获取昨日未完成任务 |
| POST | /api/tasks | 创建任务 |
| PUT | /api/tasks/{id} | 更新任务 |
| DELETE | /api/tasks/{id} | 删除任务 |
| POST | /api/tasks/{id}/carry-over | 启用到今天 |

## 数据库

SQLite 数据库文件 `tasks.db`：

| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER | 主键 |
| title | TEXT | 任务标题 |
| description | TEXT | 任务描述 |
| result | TEXT | 完成结果 |
| is_urgent | BOOLEAN | 是否加急 |
| is_important | BOOLEAN | 是否重要 |
| is_completed | BOOLEAN | 是否完成 |
| task_date | TEXT | 任务日期 |
| created_at | TEXT | 创建时间 |
| completed_at | TEXT | 完成时间 |

## 注意事项

- 端口 51380 需未被占用
- 首次运行可能需要几秒钟启动
- 关闭控制台窗口即可停止服务器
- 数据库文件在 exe 同目录，可备份
