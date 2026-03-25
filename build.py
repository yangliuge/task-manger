"""
构建脚本 - 构建前端并准备打包
运行: python build.py
"""
import os
import subprocess
import shutil
import sys

# 路径配置
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.join(PROJECT_ROOT, "backend")
FRONTEND_DIR = os.path.join(PROJECT_ROOT, "frontend")
DIST_DIR = os.path.join(PROJECT_ROOT, "dist")
STATIC_DIR = os.path.join(BACKEND_DIR, "static")


def run_command(cmd, cwd=None, shell=False):
    """运行命令并打印输出"""
    print(f"\n>>> Running: {' '.join(cmd) if isinstance(cmd, list) else cmd}")
    result = subprocess.run(
        cmd,
        cwd=cwd,
        shell=shell,
        capture_output=False
    )
    return result.returncode == 0


def build_frontend():
    """构建 Vue 前端"""
    print("\n" + "=" * 50)
    print("Building Frontend...")
    print("=" * 50)

    # 安装前端依赖
    print("\n[1/3] Installing frontend dependencies...")
    if not run_command(["npm", "install"], cwd=FRONTEND_DIR):
        print("Failed to install npm dependencies")
        return False

    # 构建前端
    print("\n[2/3] Building frontend...")
    if not run_command(["npm", "run", "build"], cwd=FRONTEND_DIR):
        print("Failed to build frontend")
        return False

    # 复制静态文件到后端
    print("\n[3/3] Copying static files...")
    dist_frontend = os.path.join(FRONTEND_DIR, "dist")

    if not os.path.exists(dist_frontend):
        print(f"Frontend dist folder not found: {dist_frontend}")
        return False

    # 创建 static 目录（如果不存在）
    os.makedirs(STATIC_DIR, exist_ok=True)

    # 复制所有文件
    for item in os.listdir(dist_frontend):
        src = os.path.join(dist_frontend, item)
        dst = os.path.join(STATIC_DIR, item)
        if os.path.isdir(src):
            if os.path.exists(dst):
                shutil.rmtree(dst)
            shutil.copytree(src, dst)
        else:
            shutil.copy2(src, dst)

    print(f"\nStatic files copied to: {STATIC_DIR}")
    return True


def main():
    print("=" * 50)
    print("Task Manager - Build Script")
    print("=" * 50)

    # 构建前端
    if not build_frontend():
        print("\nBuild failed!")
        sys.exit(1)

    print("\n" + "=" * 50)
    print("Build completed successfully!")
    print("=" * 50)
    print("\nNext steps:")
    print("1. Go to backend folder: cd backend")
    print("2. Install PyInstaller: uv add pyinstaller")
    print("3. Build executable: pyinstaller build.spec")
    print("4. Find your .exe in the dist folder")


if __name__ == "__main__":
    main()