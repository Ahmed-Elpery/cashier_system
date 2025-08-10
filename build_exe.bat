@echo off
cd /d E:\cassshh\cashier_system

echo 🔄 Removing old build files...
rmdir /s /q build
rmdir /s /q dist
del /q main.spec

echo 🛠️ Building new EXE with PyInstaller...
pyinstaller --onefile --windowed --icon=assets\icon.ico main.py

echo ✅ Done! New EXE created at dist\main.exe
pause
