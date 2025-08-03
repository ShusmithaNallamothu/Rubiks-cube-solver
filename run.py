#!/usr/bin/env python3
import os
from app import app

if __name__ == '__main__':
    print("🎮 Starting Rubik's Cube Solver...")
    print("🌐 Open your browser to: http://localhost:5000")
    print("⏹️  Press Ctrl+C to stop")
    app.run(
        host='127.0.0.1',  
        port=5000,
        debug=False  
    )