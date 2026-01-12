@echo off
echo ======================================
echo   AI PDF Knowledge Assistant
echo ======================================
echo.

REM 切換到目前檔案所在的資料夾
cd /d "%~dp0"

REM 執行 Python 程式
python doc_ai_pdf_folder_memory-v1.py

echo.
echo Program ended.
pause
