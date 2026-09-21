from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parent

print("ORATIO Django project")
print()
print("1) Install Ollama from https://ollama.com/")
print("2) Pull the local AI model:")
print("   ollama pull qwen3:4b-instruct")
print("3) Start ORATIO:")
print("   python manage.py runserver")
print()
if shutil.which("ollama"):
    print("Ollama command detected on PATH.")
else:
    print("Ollama command was not found on PATH yet. Install/restart the terminal after installing Ollama.")
