# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller 打包配置文件
运行: pyinstaller build.spec
"""
import os
import sys

# 路径配置
BLOCK_ALIVE = False
CURRENT_DIR = os.path.abspath(".")

# 收集数据文件 - 包含静态文件
datas = [
    # 如果 static 目录存在，则包含它
    (os.path.join(CURRENT_DIR, 'static'), 'static'),
]

# 隐藏导入 - fastapi 和相关依赖
hidden_imports = [
    'fastapi',
    'uvicorn',
    'uvicorn.runners',
    'pydantic',
    'pydantic._internal',
    'sqlite3',
    'typing',
    'datetime',
    'os',
    'sys',
]

a = Analysis(
    ['main.py'],
    pathex=[CURRENT_DIR],
    binaries=[],
    datas=datas,
    hiddenimports=hidden_imports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=None,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=None)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='task-manager',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,  # 显示控制台窗口
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,  # 可以添加图标
)