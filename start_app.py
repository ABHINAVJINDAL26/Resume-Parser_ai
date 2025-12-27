import subprocess
import sys
import os
import time

def run_servers():
    print("🚀 Starting Resume Parser Application...")
    
    # Backend directory
    backend_dir = os.path.join(os.getcwd(), "resume-parser-ai", "backend", "app")
    frontend_dir = os.path.join(os.getcwd(), "resume-parser-ai", "frontend")
    
    try:
        # Start backend server
        print("📡 Starting Backend Server (FastAPI)...")
        backend_process = subprocess.Popen(
            ["uvicorn", "main_simple:app", "--reload", "--host", "0.0.0.0", "--port", "8000"],
            cwd=backend_dir,
            shell=True
        )
        
        # Wait a moment for backend to start
        time.sleep(3)
        
        # Start frontend server
        print("🌐 Starting Frontend Server (React)...")
        frontend_process = subprocess.Popen(
            ["npm", "start"],
            cwd=frontend_dir,
            shell=True
        )
        
        print("\n✅ Both servers are starting!")
        print("🔗 Backend API: http://localhost:8000")
        print("🔗 Frontend App: http://localhost:3000")
        print("\n⚠️  Press Ctrl+C to stop both servers")
        
        # Wait for both processes
        try:
            backend_process.wait()
            frontend_process.wait()
        except KeyboardInterrupt:
            print("\n🛑 Stopping servers...")
            backend_process.terminate()
            frontend_process.terminate()
            print("✅ Servers stopped successfully!")
            
    except Exception as e:
        print(f"❌ Error starting servers: {e}")
        sys.exit(1)

if __name__ == "__main__":
    run_servers()