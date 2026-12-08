"""Start the Django server and automatically open Travel Expense Manager in Google Chrome."""

import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import threading
import time
import webbrowser

HOST = os.environ.get("DJANGO_HOST", "127.0.0.1")
PORT = int(os.environ.get("DJANGO_PORT", "8000"))
URL = f"http://{HOST}:{PORT}/"


def find_chrome_executable() -> str | None:
    """Locate Google Chrome executable on Windows if installed."""
    candidates = [
        Path(os.environ.get("PROGRAMFILES", r"C:\Program Files")) / "Google" / "Chrome" / "Application" / "chrome.exe",
        Path(os.environ.get("PROGRAMFILES(X86)", r"C:\Program Files (x86)")) / "Google" / "Chrome" / "Application" / "chrome.exe",
        Path(os.environ.get("LOCALAPPDATA", "")) / "Google" / "Chrome" / "Application" / "chrome.exe",
    ]
    for path in candidates:
        if path and path.is_file():
            return str(path)
    return shutil.which("chrome") or shutil.which("google-chrome")


def open_in_google_chrome(url: str) -> None:
    """Wait until the Django HTTP server is listening, then launch Google Chrome."""
    deadline = time.time() + 20.0
    while time.time() < deadline:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(0.5)
            if sock.connect_ex((HOST, PORT)) == 0:
                break
        time.sleep(0.25)

    chrome_exe = find_chrome_executable()
    if chrome_exe:
        try:
            subprocess.Popen([chrome_exe, url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return
        except OSError:
            pass
    webbrowser.open(url)


def main() -> None:
    """Launch Django development server and open the app in Google Chrome."""
    project_root = Path(__file__).resolve().parent
    print(f"Starting Travel Expense Manager (Django) on {URL} ...")
    print("Opening in Google Chrome. Press Ctrl+C in this window to stop the server.")

    opener = threading.Thread(target=open_in_google_chrome, args=(URL,), daemon=True)
    opener.start()

    cmd = [sys.executable, str(project_root / "manage.py"), "runserver", f"{HOST}:{PORT}"]
    try:
        subprocess.run(cmd, cwd=str(project_root), check=False)
    except KeyboardInterrupt:
        print("\nServer stopped.")


if __name__ == "__main__":
    main()
