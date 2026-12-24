<div align="center">
  <img src="resources/icon.png" alt="Control TV icon" width="84" />
  <h1>📺 Control TV</h1>
  <p>Cross-platform Python desktop application for controlling Android TV over your local network, featuring a full remote, keyboard mode, and autostart support.</p>

  [![Actions status](https://github.com/BushlanovDev/android-tv-remote-control-desktop/actions/workflows/check.yml/badge.svg)](https://github.com/BushlanovDev/android-tv-remote-control-desktop/actions)
  [![Python](https://img.shields.io/badge/Python-3.12%2B-brightgreen)](https://www.python.org/downloads/)
  [![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-brightgreen)]()
  [![License](https://img.shields.io/badge/License-MIT-brightgreen.svg)](LICENSE)

  <br />

  <a href="https://github.com/BushlanovDev/android-tv-remote-control-desktop">
    <img src="https://img.shields.io/badge/Original%20Repository-BushlanovDev-181717?style=for-the-badge&logo=github" alt="Original repository" />
  </a>
</div>

---

## 🌟 Description

**Attention:** This application is designed to control **Android TV** devices within the **same local network**. It scans for available devices and lets you connect to them; if the first scan fails to detect your TV, try scanning again.

<div align="center">
  <img src="resources/screenshot.png" alt="Control TV Screenshot" width="800" />
</div>

## 🧩 Project Structure

* `main.py`: entry point and main application coordination.
* `remote_control.py`: basic remote control and connection handling.
* `full_remote.py`: full remote control view.
* `keyboard_mode.py`: text and key input mode from your computer.
* `ui_widgets.py`: custom UI widgets.
* `autostart.py`: autostart configuration.
* `keys/`: local storage for keys/session data (do not commit sensitive credentials).
* `TECLAS.txt`: key mapping reference.

## 💻 Run from Source

```bash
git clone <YOUR-REPO-URL>
cd control-tv

python -m venv venv
# Windows:
venv\Scripts\activate
# Linux / macOS:
source venv/bin/activate

pip install -r requirements.txt
python main.py
