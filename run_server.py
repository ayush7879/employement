"""
Script to run the FastAPI server with proper configuration
"""

import uvicorn
from config import API_HOST, API_PORT

if __name__ == "__main__":
    print("🚀 Starting Employee Management API Server")
    print(f"📍 Server will run on: http://{API_HOST}:{API_PORT}")
    print(f"📚 API Documentation: http://{API_HOST}:{API_PORT}/docs")
    print("=" * 60)
    
    uvicorn.run(
        "main:app",
        host=API_HOST,
        port=API_PORT,
        reload=True,  # Auto-reload on code changes
        log_level="info"
    )
