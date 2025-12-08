#!/usr/bin/env python3
"""
Run script for IaC Factory GUI.
This script ensures proper Python path setup and starts the server.
"""
import sys
import os
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Now we can import and run
if __name__ == "__main__":
    import uvicorn
    from gui.backend.main import app
    
    print("🚀 Starting IaC Factory GUI...")
    print("📍 Server will be available at: http://localhost:8000")
    print("⏹️  Press Ctrl+C to stop\n")
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=True,
        reload_dirs=[str(project_root / "gui")]
    )
