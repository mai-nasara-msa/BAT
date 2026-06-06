"""
╔══════════════════════════════════════════════════════════════════╗
║  BAT DESKTOP LAUNCHER — Phase 4                                  ║
║  Biostatistical Analytical Tool                                  ║
║  Created by Mustapha Sheriff Adetunji · Agri-Tech Innovator      ║
║                                                                  ║
║  This file is the entry point for the .exe desktop app.          ║
║  It launches the Streamlit server and opens the browser          ║
║  automatically — no terminal, no commands needed.                ║
╚══════════════════════════════════════════════════════════════════╝
"""

import sys
import os
import time
import socket
import threading
import webbrowser
import subprocess
import tkinter as tk
from tkinter import ttk
import queue

# ─────────────────────────────────────────────
#  RESOLVE PATHS (works both frozen .exe and raw .py)
# ─────────────────────────────────────────────
def get_base_path():
    """Return the base directory whether running as .exe or .py"""
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))

BASE_DIR = get_base_path()
APP_PY   = os.path.join(BASE_DIR, "app.py")
PORT     = 8501

# ─────────────────────────────────────────────
#  PORT CHECKER
# ─────────────────────────────────────────────
def is_port_free(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex(("127.0.0.1", port)) != 0

def find_free_port(start=8501):
    for p in range(start, start + 20):
        if is_port_free(p):
            return p
    return start

def wait_for_server(port, timeout=30):
    """Poll until Streamlit is accepting connections."""
    start = time.time()
    while time.time() - start < timeout:
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=1):
                return True
        except OSError:
            time.sleep(0.4)
    return False

# ─────────────────────────────────────────────
#  SPLASH SCREEN (Tkinter)
# ─────────────────────────────────────────────
class SplashScreen:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("BAT — Launching...")
        self.root.resizable(False, False)
        self.root.overrideredirect(True)          # Borderless window

        # ── Colours ──
        BG      = "#070f1e"
        TEAL    = "#00d4aa"
        WHITE   = "#e2e8f0"
        MUTED   = "#475569"
        BORDER  = "#1a2d45"

        W, H = 480, 320
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        x  = (sw - W) // 2
        y  = (sh - H) // 2
        self.root.geometry(f"{W}x{H}+{x}+{y}")
        self.root.configure(bg=BG)

        # ── Border frame ──
        border = tk.Frame(self.root, bg=BORDER, bd=0)
        border.place(x=0, y=0, width=W, height=H)
        inner = tk.Frame(border, bg=BG, bd=0)
        inner.place(x=1, y=1, width=W-2, height=H-2)

        # ── Teal top accent ──
        tk.Frame(inner, bg=TEAL, height=3).pack(fill="x", side="top")

        # ── Logo emoji + name ──
        tk.Label(inner, text="🧬", font=("Segoe UI Emoji", 42),
                 bg=BG, fg=TEAL).pack(pady=(28, 4))

        tk.Label(inner, text="Biostatistical Analytical Tool",
                 font=("Segoe UI", 16, "bold"),
                 bg=BG, fg=WHITE).pack()

        tk.Label(inner, text="AI · POWERED · SCIENTIFIC ANALYSIS",
                 font=("Courier New", 7),
                 bg=BG, fg=TEAL, letter_spacing=3).pack(pady=(2, 0))

        # ── Status label ──
        self.status_var = tk.StringVar(value="Initialising...")
        tk.Label(inner, textvariable=self.status_var,
                 font=("Segoe UI", 9),
                 bg=BG, fg=MUTED).pack(pady=(20, 6))

        # ── Progress bar ──
        style = ttk.Style()
        style.theme_use("default")
        style.configure("BAT.Horizontal.TProgressbar",
                        troughcolor=BORDER,
                        background=TEAL,
                        bordercolor=BG,
                        lightcolor=TEAL,
                        darkcolor=TEAL)
        self.progress = ttk.Progressbar(inner, style="BAT.Horizontal.TProgressbar",
                                        length=360, mode="determinate")
        self.progress.pack(pady=4)

        # ── Version + creator ──
        tk.Label(inner, text="Phase 4 · v4.0.0",
                 font=("Courier New", 7),
                 bg=BG, fg=MUTED).pack(pady=(14, 0))

        tk.Label(inner, text="Created by Mustapha Sheriff Adetunji · Agri-Tech Innovator",
                 font=("Segoe UI", 7),
                 bg=BG, fg=MUTED).pack()

        # ── Teal bottom accent ──
        tk.Frame(inner, bg=TEAL, height=2).pack(fill="x", side="bottom")

        self.msg_queue = queue.Queue()
        self._poll_queue()

    def _poll_queue(self):
        try:
            while True:
                msg = self.msg_queue.get_nowait()
                if msg[0] == "status":
                    self.status_var.set(msg[1])
                elif msg[0] == "progress":
                    self.progress["value"] = msg[1]
                elif msg[0] == "close":
                    self.root.destroy()
                    return
        except queue.Empty:
            pass
        self.root.after(80, self._poll_queue)

    def update(self, status, pct):
        self.msg_queue.put(("status", status))
        self.msg_queue.put(("progress", pct))

    def close(self):
        self.msg_queue.put(("close", None))

    def run(self):
        self.root.mainloop()


# ─────────────────────────────────────────────
#  STREAMLIT PROCESS LAUNCHER
# ─────────────────────────────────────────────
def launch_streamlit(port, log_queue):
    """Start Streamlit as a subprocess."""
    python_exe = sys.executable

    cmd = [
        python_exe, "-m", "streamlit", "run",
        APP_PY,
        f"--server.port={port}",
        "--server.headless=true",
        "--server.enableCORS=false",
        "--server.enableXsrfProtection=false",
        "--browser.gatherUsageStats=false",
        "--theme.base=dark",
        "--theme.primaryColor=#00d4aa",
        "--theme.backgroundColor=#070f1e",
        "--theme.secondaryBackgroundColor=#111827",
        "--theme.textColor=#e2e8f0",
    ]

    proc = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        cwd=BASE_DIR,
        creationflags=subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
    )
    log_queue.put(("pid", proc.pid))
    for line in proc.stdout:
        log_queue.put(("log", line.decode("utf-8", errors="ignore").strip()))
    proc.wait()
    log_queue.put(("done", proc.returncode))


# ─────────────────────────────────────────────
#  SYSTEM TRAY (Windows — optional)
# ─────────────────────────────────────────────
def setup_tray(port, proc_pid):
    """Create a system tray icon (Windows only, requires pystray + Pillow)."""
    try:
        import pystray
        from PIL import Image, ImageDraw

        # Draw a simple teal circle icon
        img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.ellipse([4, 4, 60, 60], fill=(0, 212, 170, 255))
        d.text((20, 18), "B", fill=(7, 15, 30, 255),
               font=None)

        def open_browser(icon, item):
            webbrowser.open(f"http://localhost:{port}")

        def quit_app(icon, item):
            icon.stop()
            try:
                import psutil
                p = psutil.Process(proc_pid)
                for child in p.children(recursive=True):
                    child.kill()
                p.kill()
            except Exception:
                pass
            os._exit(0)

        menu = pystray.Menu(
            pystray.MenuItem("Open BAT", open_browser, default=True),
            pystray.MenuItem("Quit BAT",  quit_app),
        )
        icon = pystray.Icon("BAT", img,
                            "BAT — Biostatistical Analytical Tool", menu)
        icon.run()
    except ImportError:
        pass   # pystray/Pillow not installed — skip tray


# ─────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────
def main():
    port = find_free_port(PORT)
    log_queue = queue.Queue()

    # ── Show splash screen in main thread ──
    splash = SplashScreen()

    def background_launch():
        splash.update("Starting BAT server...", 10)

        # Launch Streamlit in a daemon thread
        st_thread = threading.Thread(target=launch_streamlit,
                                     args=(port, log_queue), daemon=True)
        st_thread.start()

        splash.update("Loading statistical modules...", 30)
        time.sleep(1.2)

        splash.update("Waiting for server...", 55)
        ok = wait_for_server(port, timeout=40)

        if not ok:
            splash.update("Could not start server. Check Python installation.", 100)
            time.sleep(3)
            splash.close()
            return

        splash.update("Opening BAT in your browser...", 85)
        time.sleep(0.5)

        # Get server PID for tray
        pid = None
        try:
            pid = log_queue.get_nowait()[1]
        except Exception:
            pass

        webbrowser.open(f"http://localhost:{port}")
        splash.update("BAT is ready! ✓", 100)
        time.sleep(1.2)
        splash.close()

        # Start system tray (keeps app alive)
        if pid:
            setup_tray(port, pid)

    bg = threading.Thread(target=background_launch, daemon=True)
    bg.start()
    splash.run()   # Blocks until splash closes


if __name__ == "__main__":
    main()
