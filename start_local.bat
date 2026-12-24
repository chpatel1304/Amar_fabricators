@echo off
title Amar Fabricators - Phase 2 Local Server
cd /d "%~dp0"

if not exist "venv\Scripts\python.exe" (
    echo Creating Python virtual environment...
    python -m venv venv
)

echo Installing dependencies...
venv\Scripts\python.exe -m pip install -r requirements.txt

echo Running database migrations...
venv\Scripts\python.exe manage.py migrate

echo Seeding Phase 2 demo data (idempotent)...
venv\Scripts\python.exe manage.py seed_phase2

echo.
echo ======================================================
echo  Public Website : http://127.0.0.1:8000/
echo  CMS Portal     : http://127.0.0.1:8000/cms/
echo  CMS Login      : admin / Admin@Amar
echo ======================================================
echo.
venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
