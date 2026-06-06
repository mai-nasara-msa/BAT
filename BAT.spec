# -*- mode: python ; coding: utf-8 -*-
#
# BAT.spec — PyInstaller build specification
# Biostatistical Analytical Tool · Phase 4 · v4.0.0
# Created by Mustapha Sheriff Adetunji · Agri-Tech Innovator
#
# To build: pyinstaller BAT.spec
#

import sys
import os
from PyInstaller.utils.hooks import collect_data_files, collect_submodules

block_cipher = None

# ─────────────────────────────────────────────
#  COLLECT DATA FILES
# ─────────────────────────────────────────────
datas = []

# Streamlit static files (required for web UI)
try:
    import streamlit
    st_path = os.path.dirname(streamlit.__file__)
    datas += [(os.path.join(st_path, "static"),   "streamlit/static")]
    datas += [(os.path.join(st_path, "runtime"),  "streamlit/runtime")]
    datas += [(os.path.join(st_path, "components"),"streamlit/components")]
except Exception:
    pass

# Plotly static assets
datas += collect_data_files("plotly")

# Statsmodels datasets
datas += collect_data_files("statsmodels")

# Scipy data
datas += collect_data_files("scipy")

# ReportLab fonts
try:
    import reportlab
    rl_path = os.path.dirname(reportlab.__file__)
    datas += [(os.path.join(rl_path, "fonts"), "reportlab/fonts")]
    datas += [(os.path.join(rl_path, "graphics"), "reportlab/graphics")]
except Exception:
    pass

# BAT app files
datas += [
    ("app.py",         "."),
    ("bat_export.py",  "."),
    ("BAT_logo.svg",   "."),
]

# ─────────────────────────────────────────────
#  HIDDEN IMPORTS (modules PyInstaller misses)
# ─────────────────────────────────────────────
hidden_imports = [
    # Streamlit internals
    "streamlit",
    "streamlit.web.cli",
    "streamlit.runtime.scriptrunner.magic_funcs",
    "streamlit.components.v1",

    # Data science
    "pandas",
    "numpy",
    "scipy",
    "scipy.stats",
    "scipy.special",
    "scipy.linalg",
    "statsmodels",
    "statsmodels.api",
    "statsmodels.stats.multicomp",
    "statsmodels.duration.hazard_regression",
    "statsmodels.genmod",
    "sklearn",
    "sklearn.metrics",

    # Visualisation
    "plotly",
    "plotly.express",
    "plotly.graph_objects",
    "plotly.subplots",

    # Export
    "reportlab",
    "reportlab.lib",
    "reportlab.platypus",
    "reportlab.pdfgen",
    "docx",
    "docx.shared",
    "docx.enum.text",
    "docx.oxml",

    # File I/O
    "openpyxl",
    "xlrd",

    # Network / async
    "tornado",
    "tornado.web",
    "tornado.ioloop",
    "click",
    "altair",
    "pyarrow",

    # Anthropic AI
    "anthropic",
    "httpx",

    # GUI
    "tkinter",
    "tkinter.ttk",
    "queue",
]

# Collect all streamlit submodules
hidden_imports += collect_submodules("streamlit")
hidden_imports += collect_submodules("statsmodels")

# ─────────────────────────────────────────────
#  ANALYSIS
# ─────────────────────────────────────────────
a = Analysis(
    ["bat_launcher.py"],
    pathex=["."],
    binaries=[],
    datas=datas,
    hiddenimports=hidden_imports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        "matplotlib",   # Not used — saves ~30 MB
        "IPython",
        "jupyter",
        "notebook",
        "pytest",
        "test",
        "tests",
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

# ─────────────────────────────────────────────
#  PACKAGE
# ─────────────────────────────────────────────
pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

# ─────────────────────────────────────────────
#  SINGLE-FILE EXE
# ─────────────────────────────────────────────
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name="BAT",                    # Output: BAT.exe
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,                      # Compress with UPX if available
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,                 # ← No black terminal window
    disable_windowed_traceback=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    # icon="BAT_icon.ico",         # Uncomment after converting logo to .ico
    version_info={
        "CompanyName":    "Mustapha Sheriff Adetunji",
        "ProductName":    "Biostatistical Analytical Tool",
        "ProductVersion": "4.0.0",
        "FileVersion":    "4.0.0.0",
        "FileDescription":"BAT — AI-Powered Biostatistical Analysis",
        "LegalCopyright": "© Mustapha Sheriff Adetunji",
    }
)
