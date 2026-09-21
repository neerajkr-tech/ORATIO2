@echo off
cd /d %~dp0

echo =====================================
echo ORATIO - Local Open-Source AI Setup
echo =====================================
where ollama >nul 2>nul
if errorlevel 1 (
    echo.
    echo Ollama was not found on PATH.
    echo Install it from https://ollama.com/ and restart this terminal.
    echo.
) else (
    echo Ollama detected.
    echo Checking Qwen3 model...
    ollama list | findstr /i "qwen3:4b-instruct" >nul 2>nul
    if errorlevel 1 (
        echo Pulling Qwen3 4B Instruct...
        ollama pull qwen3:4b-instruct
    ) else (
        echo Qwen3 4B Instruct is already installed.
    )
)

python -m pip install -r requirements.txt
python manage.py check
python manage.py runserver
