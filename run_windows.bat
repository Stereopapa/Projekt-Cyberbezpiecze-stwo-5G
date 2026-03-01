:: run_windows.bat
@echo off

echo Running secure2FA
call venv/Scripts/activate
uvicorn app.main:app --host 0.0.0.0 --port 8000
