@echo off
:: ╔══════════════════════════════════════════════════════════════════╗
:: ║  BAT — Quick Launcher                                            ║
:: ║  Double-click this file to start BAT instantly                   ║
:: ║  (No .exe needed — runs directly from Python)                    ║
:: ╚══════════════════════════════════════════════════════════════════╝

title BAT — Biostatistical Analytical Tool
color 0A

echo.
echo  Starting Biostatistical Analytical Tool (BAT)...
echo  Created by Mustapha Sheriff Adetunji ^| Agri-Tech Innovator
echo.

:: Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo  ERROR: Python not found. Install from python.org
    pause
    exit /b 1
)

:: Check if requirements installed
python -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo  Installing dependencies (first time only)...
    pip install -r requirements.txt --user --quiet
)

echo  Opening BAT in your browser...
echo  (Press Ctrl+C in this window to stop BAT)
echo.

start "" http://localhost:8501
python -m streamlit run app.py ^
    --server.headless=true ^
    --theme.base=dark ^
    --theme.primaryColor=#00d4aa ^
    --theme.backgroundColor=#070f1e ^
    --theme.secondaryBackgroundColor=#111827 ^
    --theme.textColor=#e2e8f0

pause
