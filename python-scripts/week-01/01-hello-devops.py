# 01-hello-devops.py
# My first Python script as a future Platform Engineer

import sys
import platform
import os

# Print header
print("=" * 50)
print("Python Environment Information")
print("=" * 50)

# Python version
print(f"Python Version: {sys.version}")

# Operating system
print(f"Operating System: {platform.system()}")
print(f"OS Version: {platform.version()}")

# Machine info
print(f"Machine: {platform.machine()}")
print(f"Processor: {platform.processor()}")

# Current user
print(f"Current User: {os.getlogin()}")

# Current working directory
print(f"Working Directory: {os.getcwd()}")

# Python executable location
print(f"Python Location: {sys.executable}")

print("=" * 50)
print("My DevOps journey starts today!")
print("=" * 50)