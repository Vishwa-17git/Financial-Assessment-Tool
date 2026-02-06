"""
Financial Health Assessment Tool - Initialization Script

Run this to set up the complete development environment.
"""

import os
import sys
import subprocess
from pathlib import Path


def run_command(cmd, cwd=None, description=""):
    """Run a shell command and handle errors"""
    print(f"\n{'='*60}")
    print(f"📦 {description}")
    print(f"{'='*60}")
    
    try:
        result = subprocess.run(cmd, shell=True, cwd=cwd, check=True)
        print(f"✅ {description} - Complete")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} - Failed")
        print(f"Error: {e}")
        return False


def main():
    print("""
    ╔════════════════════════════════════════════════════════════╗
    ║  Financial Health Assessment Tool - Setup Script           ║
    ║                                                            ║
    ║  This script sets up the complete development environment ║
    ╚════════════════════════════════════════════════════════════╝
    """)

    project_root = Path(__file__).parent.parent
    backend_dir = project_root / "backend"
    frontend_dir = project_root / "frontend"

    # Step 1: Backend Setup
    print("\n🔧 BACKEND SETUP")
    
    if run_command(
        f"cd {backend_dir} && python -m venv venv",
        description="Creating Python virtual environment"
    ):
        venv_activate = str(backend_dir / "venv" / "bin" / "activate")
        
        run_command(
            f"source {venv_activate} && pip install --upgrade pip",
            cwd=backend_dir,
            description="Upgrading pip"
        )
        
        run_command(
            f"source {venv_activate} && pip install -r requirements.txt",
            cwd=backend_dir,
            description="Installing Python dependencies"
        )
        
        # Copy .env file
        env_example = backend_dir / ".env.example"
        env_file = backend_dir / ".env"
        
        if env_example.exists() and not env_file.exists():
            import shutil
            shutil.copy(env_example, env_file)
            print(f"✅ Created .env file (edit with your secrets)")
        
        print("""
        📝 Next steps for backend:
           1. Edit backend/.env with your actual secrets:
              - OPENAI_API_KEY: Get from https://platform.openai.com
              - ENCRYPTION_MASTER_KEY: Generate 32-byte base64 key
              - DATABASE_URL: Update PostgreSQL credentials
           
           2. Start PostgreSQL (Docker or local installation)
           
           3. Run migrations:
              cd backend && alembic upgrade head
           
           4. Start server:
              cd backend && source venv/bin/activate && uvicorn app:app --reload
        """)

    # Step 2: Frontend Setup
    print("\n⚛️ FRONTEND SETUP")
    
    if run_command(
        f"cd {frontend_dir} && npm install",
        description="Installing Node dependencies"
    ):
        print("""
        📝 Next steps for frontend:
           1. Start development server:
              cd frontend && npm run dev
           
           2. Open http://localhost:3000 in your browser
        """)

    # Step 3: Docker Setup (Optional)
    print("\n🐳 DOCKER SETUP (Optional)")
    print("""
    To run the entire stack in Docker:
    
    1. Ensure .env files are configured
    2. Run: docker-compose up -d
    3. Access:
       - API: http://localhost:8000
       - Frontend: http://localhost:3000
       - API Docs: http://localhost:8000/docs
    """)

    # Summary
    print(f"""
    
    ╔════════════════════════════════════════════════════════════╗
    ║  ✅ SETUP COMPLETE                                         ║
    ║                                                            ║
    ║  Your Financial Health Assessment Tool is ready!           ║
    ║                                                            ║
    ║  Quick Start:                                              ║
    ║  1. Edit backend/.env with your secrets                    ║
    ║  2. Start PostgreSQL                                       ║
    ║  3. Backend: cd backend && uvicorn app:app --reload        ║
    ║  4. Frontend: cd frontend && npm run dev                   ║
    ║  5. Open http://localhost:3000                             ║
    ║                                                            ║
    ║  Documentation:                                            ║
    ║  - Solution Design: SOLUTION_DESIGN.md                     ║
    ║  - API Spec: docs/API_SPEC.md                              ║
    ║  - README: README.md                                       ║
    ║                                                            ║
    ║  For hackathon judges:                                     ║
    ║  - See SOLUTION_DESIGN.md for complete architecture       ║
    ║  - API docs auto-generated at /docs when backend runs      ║
    ║  - Example data can be seeded with ./scripts/seed_data.py  ║
    ║                                                            ║
    ╚════════════════════════════════════════════════════════════╝
    """)


if __name__ == "__main__":
    main()
