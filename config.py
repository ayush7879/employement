import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# MongoDB configuration
MONGODB_URL = os.getenv("MONGODB_URL", "mongodb+srv://ayush:ayush@cluster0.w5f5csq.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")
DATABASE_NAME = "assessment_db"
COLLECTION_NAME = "employees"

# API configuration
API_HOST = "0.0.0.0"
API_PORT = 8000
