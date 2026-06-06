# 🧬 Biostatistical Analytical Tool (BAT)
## Phase 4 — Desktop Application · v4.0.0

**Created by Mustapha Sheriff Adetunji · Agri-Tech Innovator**

---

## Files In This Folder

| File | Purpose |
|---|---|
| `app.py` | Main BAT application |
| `bat_export.py` | PDF & Word report engine |
| `bat_launcher.py` | Desktop launcher with splash screen |
| `BAT.spec` | PyInstaller build configuration |
| `BUILD.bat` | **Double-click to build BAT.exe** |
| `RUN_BAT.bat` | **Double-click to run BAT now** (no build needed) |
| `requirements.txt` | All Python dependencies |
| `BAT_logo.svg` | App logo |

---

## Option A — Run Right Now (No Build Needed)

1. Make sure Python is installed (python.org)
2. **Double-click `RUN_BAT.bat`**
3. BAT opens in your browser automatically

First run installs dependencies automatically.

---

## Option B — Build BAT.exe (Share With Anyone)

### Steps

1. Put ALL files in one folder on your Desktop
2. **Double-click `BUILD.bat`**
3. Wait 5–10 minutes
4. Find `BAT.exe` inside the `dist\` folder
5. Double-click it — splash screen appears, browser opens automatically

### What the .exe does
```
Double-click BAT.exe
       ↓
Splash screen (dark, teal branded)
       ↓
BAT server starts silently in background
       ↓
Browser opens at localhost:8501 automatically
       ↓
System tray icon (right-click to quit)
```

---

## How to Share BAT.exe

Once built, BAT.exe is completely self-contained.

| Method | Notes |
|---|---|
| USB drive | Copy + plug into any Windows PC |
| Google Drive | Upload and share link |
| WhatsApp | Send as file attachment |
| GitHub Releases | Upload as release asset |

**Recipients need:** Windows 10/11 only. No Python, no installation.

---

## Troubleshooting

**"Python not found"** → Reinstall Python from python.org, tick "Add to PATH"

**"Windows protected your PC"** → Click "More info" → "Run anyway"

**Browser does not open** → Go to http://localhost:8501 manually

**BAT.exe is 200-400 MB** → Normal for PyInstaller + scientific libraries

---

## All Features

Phases 1-4 combined:
- Upload: CSV, Excel, TSV, SPSS
- Clean: missing values, duplicates, outliers
- 15+ statistical tests
- Survival analysis (KM, Log-Rank, Cox)
- Regression suite (Linear, Multiple, Logistic+ROC, Polynomial, Poisson)
- Sample size calculator + power curves
- AI interpretation (built-in + Claude API)
- 11 chart types
- Export: PDF, Word, CSV, Text
- Desktop .exe with splash screen

---

*© Mustapha Sheriff Adetunji — Agri-Tech Innovator*
*BAT Phase 4 · v4.0.0*
