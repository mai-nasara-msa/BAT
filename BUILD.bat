@echo off
:: ╔══════════════════════════════════════════════════════════════════╗
:: ║  BAT BUILD SCRIPT — Phase 4                                      ║
:: ║  Biostatistical Analytical Tool                                  ║
:: ║  Created by Mustapha Sheriff Adetunji · Agri-Tech Innovator      ║
:: ║                                                                  ║
:: ║  HOW TO USE:                                                     ║
:: ║  1. Put this file in the same folder as app.py                   ║
:: ║  2. Double-click BUILD.bat  (or right-click → Run as Admin)      ║
:: ║  3. Wait 5-10 minutes                                            ║
:: ║  4. Find BAT.exe in the dist\ folder                             ║
:: ╚══════════════════════════════════════════════════════════════════╝

title BAT — Build System v4.0.0
color 0A

echo.
echo  ██████╗  █████╗ ████████╗
echo  ██╔══██╗██╔══██╗╚══██╔══╝
echo  ██████╔╝███████║   ██║
echo  ██╔══██╗██╔══██║   ██║
echo  ██████╔╝██║  ██║   ██║
echo  ╚═════╝ ╚═╝  ╚═╝   ╚═╝
echo.
echo  Biostatistical Analytical Tool — Desktop Build System
echo  Created by Mustapha Sheriff Adetunji ^| Agri-Tech Innovator
echo  ─────────────────────────────────────────────────────────────
echo.

:: ─────────────────────────────────────────────
:: STEP 1 — Check Python
:: ─────────────────────────────────────────────
echo [STEP 1/6]  Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo  ERROR: Python not found.
    echo  Please install Python from https://python.org
    echo  and tick "Add Python to PATH" during installation.
    pause
    exit /b 1
)
python --version
echo  Python OK.
echo.

:: ─────────────────────────────────────────────
:: STEP 2 — Upgrade pip
:: ─────────────────────────────────────────────
echo [STEP 2/6]  Upgrading pip...
python -m pip install --upgrade pip --quiet
echo  pip OK.
echo.

:: ─────────────────────────────────────────────
:: STEP 3 — Install all dependencies
:: ─────────────────────────────────────────────
echo [STEP 3/6]  Installing BAT dependencies...
echo  (This may take 3-5 minutes on first run)
echo.
pip install ^
    streamlit ^
    pandas ^
    numpy ^
    plotly ^
    scipy ^
    statsmodels ^
    scikit-learn ^
    openpyxl ^
    xlrd ^
    anthropic ^
    pyreadstat ^
    reportlab ^
    python-docx ^
    pyinstaller ^
    pyinstaller-hooks-contrib ^
    --quiet --user

if errorlevel 1 (
    echo.
    echo  ERROR: Dependency installation failed.
    echo  Try running as Administrator or check your internet connection.
    pause
    exit /b 1
)
echo  All dependencies installed.
echo.

:: ─────────────────────────────────────────────
:: STEP 4 — Convert SVG logo to ICO (optional)
:: ─────────────────────────────────────────────
echo [STEP 4/6]  Preparing icon...
python -c "
try:
    from PIL import Image
    import cairosvg, io
    svg_data = open('BAT_logo.svg','rb').read()
    png_data = cairosvg.svg2png(bytestring=svg_data, output_width=256, output_height=256)
    img = Image.open(io.BytesIO(png_data))
    img.save('BAT_icon.ico', format='ICO', sizes=[(16,16),(32,32),(48,48),(256,256)])
    print('  Icon converted: BAT_icon.ico')
except Exception as e:
    print(f'  Icon conversion skipped ({e}) - using default icon')
"
echo.

:: ─────────────────────────────────────────────
:: STEP 5 — Build .exe with PyInstaller
:: ─────────────────────────────────────────────
echo [STEP 5/6]  Building BAT.exe with PyInstaller...
echo  (This takes 5-10 minutes — please wait)
echo.

:: Clean previous build
if exist "dist\BAT.exe" del /f "dist\BAT.exe"
if exist "build" rmdir /s /q "build"

:: Run PyInstaller
python -m PyInstaller BAT.spec --clean --noconfirm

if errorlevel 1 (
    echo.
    echo  ERROR: PyInstaller build failed.
    echo  Check the output above for details.
    pause
    exit /b 1
)

:: ─────────────────────────────────────────────
:: STEP 6 — Verify & report
:: ─────────────────────────────────────────────
echo.
echo [STEP 6/6]  Verifying build...

if exist "dist\BAT.exe" (
    echo.
    echo  ╔══════════════════════════════════════════════════════════════╗
    echo  ║                    BUILD SUCCESSFUL!                         ║
    echo  ╠══════════════════════════════════════════════════════════════╣
    for %%A in ("dist\BAT.exe") do (
        echo  ║  File:    dist\BAT.exe                                        ║
        echo  ║  Size:    %%~zA bytes                                         ║
    )
    echo  ║                                                              ║
    echo  ║  HOW TO USE:                                                 ║
    echo  ║  1. Go to the  dist\  folder                                 ║
    echo  ║  2. Double-click  BAT.exe                                    ║
    echo  ║  3. BAT opens in your browser automatically                  ║
    echo  ║                                                              ║
    echo  ║  TO SHARE:                                                   ║
    echo  ║  Copy BAT.exe to a USB drive, WhatsApp, or Google Drive      ║
    echo  ║  Anyone can run it — no Python installation needed           ║
    echo  ╚══════════════════════════════════════════════════════════════╝
    echo.
    echo  Created by Mustapha Sheriff Adetunji ^| Agri-Tech Innovator
    echo.

    :: Ask if user wants to test run it now
    set /p TESTRUN="  Run BAT.exe now to test? (Y/N): "
    if /i "%TESTRUN%"=="Y" start "" "dist\BAT.exe"

) else (
    echo.
    echo  ERROR: BAT.exe not found after build.
    echo  Check the PyInstaller output above for errors.
)

echo.
pause
