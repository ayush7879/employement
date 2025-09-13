"""
Setup script to configure MongoDB Atlas connection
"""

import os

def setup_mongodb_connection():
    print("🔧 MongoDB Atlas Setup")
    print("=" * 40)
    


    
    # Create connection string
    connection_string = f"mongodb+srv://ayush:ayush@cluster0.w5f5csq.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
    
    # Update config.py
    with open('config.py', 'r') as file:
        content = file.read()
    
    # Replace the connection string
    updated_content = content.replace(
        'mongodb+srv://ayush:<db_password>@cluster0.w5f5csq.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0',
        connection_string
    )
    
    with open('config.py', 'w') as file:
        file.write(updated_content)
    
    print("✅ MongoDB Atlas connection configured!")
    print("🚀 You can now run the application with: python run_server.py")

if __name__ == "__main__":
    setup_mongodb_connection()
