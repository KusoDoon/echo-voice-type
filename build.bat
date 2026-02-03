@echo off
echo ================================
echo  Building VoiceType.exe
echo ================================
echo.

echo Cleaning old build...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

echo.
echo Building with PyInstaller...
pyinstaller --onefile --windowed --name VoiceType --hidden-import=pystray --hidden-import=PIL main.py

echo.
echo ================================
echo  Build Complete!
echo ================================
echo.
echo EXE location: dist\VoiceType.exe
echo.
pause
