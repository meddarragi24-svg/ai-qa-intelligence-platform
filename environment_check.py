import sys
import platform

def check_environment():
    print("AI QA Intelligence Platform")
    print("---------------------------")

    print(f"Python version: {sys.version}")
    print(f"Operating system: {platform.system()}")
    print(f"Python executable: {sys.executable}")

if __name__ == "__main__":
    check_environment()