@echo off
title Build EXE - Prakiraan Cuaca BMKG Rungkut
echo ===================================================
echo  Memulai proses pembuatan file EXE untuk Windows
echo ===================================================
echo.

:: 1. Pastikan library requests dan pyinstaller terinstal
echo [1/3] Menginstal / memperbarui requests dan pyinstaller...
python -m pip install --upgrade pip requests pyinstaller
if errorlevel 1 (
echo [ERROR] Gagal menginstal library. Pastikan Python sudah terinstal dan ada di PATH Windows.
pause
exit /b 1
)

echo.
:: 2. Jalankan PyInstaller untuk mengemas aplikasi menjadi 1 file .exe tanpa jendela console
echo [2/3] Mengompilasi cuacagui.py menjadi EXE...
pyinstaller --onefile --windowed --name "CuacaRungkut" cuacagui.py
if errorlevel 1 (
echo [ERROR] Proses kompilasi gagal.
pause
exit /b 1
)

echo.
:: 3. Selesai
echo [3/3] Selesai!
echo File EXE Anda dapat ditemukan di:
echo %cd%\dist\CuacaRungkut.exe
echo.
pause