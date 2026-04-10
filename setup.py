#!/usr/bin/env python3
"""
Setup script for Organizational Memory & Reasoning Engine
This script helps initialize the project and install dependencies
"""

import os
import sys
import subprocess
from pathlib import Path

def run_command(cmd, cwd=None):
    """Run a shell command"""
    print(f"\n📝 Running: {' '.join(cmd)}")
    result = subprocess.run(cmd, cwd=cwd)
    if result.returncode != 0:
        print(f"❌ Command failed with return code {result.returncode}")
        return False
    return True

def setup():
    """Setup the project"""
    root_dir = Path(__file__).parent
    backend_dir = root_dir / "backend"
    frontend_dir = root_dir / "frontend"

    print("🚀 Setting up Organizational Memory & Reasoning Engine")
    print("=" * 50)

    # Backend setup
    print("\n📦 Setting up backend...")
    if not backend_dir.exists():
        print("❌ Backend directory not found")
        return False

    # Create virtual environment
    venv_dir = backend_dir / "venv"
    if not venv_dir.exists():
        print("Creating virtual environment...")
        if sys.platform == "win32":
            if not run_command([sys.executable, "-m", "venv", "venv"], cwd=backend_dir):
                return False
            activate = str(venv_dir / "Scripts" / "activate.bat")
            pip_cmd = str(venv_dir / "Scripts" / "pip")
        else:
            if not run_command(["python3", "-m", "venv", "venv"], cwd=backend_dir):
                return False
            activate = f"source {venv_dir}/bin/activate"
            pip_cmd = str(venv_dir / "bin" / "pip")
    else:
        if sys.platform == "win32":
            pip_cmd = str(venv_dir / "Scripts" / "pip")
        else:
            pip_cmd = str(venv_dir / "bin" / "pip")

    # Install backend dependencies
    print("Installing backend dependencies...")
    if not run_command([pip_cmd, "install", "-r", "requirements.txt"], cwd=backend_dir):
        return False

    # Create .env if it doesn't exist
    env_file = backend_dir / ".env"
    if not env_file.exists():
        print("Creating .env file from template...")
        env_example = backend_dir / ".env.example"
        if env_example.exists():
            with open(env_example) as f:
                content = f.read()
            with open(env_file, "w") as f:
                f.write(content)
            print("✅ .env created - please update with your API keys")

    # Frontend setup
    print("\n📦 Setting up frontend...")
    if not frontend_dir.exists():
        print("❌ Frontend directory not found")
        return False

    # Install frontend dependencies
    print("Installing frontend dependencies...")
    if not run_command(["npm", "install"], cwd=frontend_dir):
        print("⚠️  npm install failed - ensure Node.js is installed")
        return False

    print("\n" + "=" * 50)
    print("✅ Setup complete!")
    print("\n📋 Next steps:")
    print("1. Update backend/.env with your API keys")
    print("2. For development:")
    print("   - Terminal 1: cd backend && python -m uvicorn app.main:app --reload")
    print("   - Terminal 2: cd frontend && npm run dev")
    print("\n3. Or use Docker Compose:")
    print("   docker-compose up")
    print("\n4. Open http://localhost:3000 in your browser")
    return True

if __name__ == "__main__":
    success = setup()
    sys.exit(0 if success else 1)
