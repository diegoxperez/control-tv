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

## 🛠️ Modifications & New Features

Based on `BushlanovDev/android-tv-remote-control-desktop`, this fork adds the following customizations (developed with Claude's assistance):

* **Windows Executable & Autostart:** Compiled as a standalone `.exe` via `construir_exe.bat` (PyInstaller), running minimized in the system tray with an **Iniciar con Windows** option.
* **Global TV Mode (`Ctrl+Alt+T`):** Toggles TV Mode (shows an orange `MODO TV` indicator) so supported keys go directly to the TV instead of the PC.
* **Expandable Remote UI:** Adds an expand button (`⤢`) in the top-right corner next to hide (`–`) to switch between the compact view and a full physical-remote layout.
  * Grayed-out buttons (`P.MODE`, `S.MODE`, `MOUSE`, `SUBPAGE`, `REVEAL`) are hardware-only functions and cannot be sent over Wi-Fi.
  * `TEXT`, `FAV`, `TV/RAD`, `REC`, `SOURCE`, and color buttons may be ignored depending on the TV model.
* **Full Keyboard Typing:** Letter keys (including `ñ`) type directly on the TV in TV Mode; accented vowels are not sent.
* **Function Key Mapping (`F1`–`F12`):** Mapped to match keyboard icons (with or without `Fn`):
  * `F1`: Home | `F2`: Program Guide | `F3`: Search | `F4`: YouTube Music
  * `F5`: Play/Pause | `F6` / `F7`: Previous / Next | `F8` / `F9`: Volume Down / Up
  * `F10`: Mute | `F11`: Input / Source (HDMI, TV) | `F12`: Menu
  * `Pause`: Power | `Insert`: Info
* **Key Reference:** Full mapping is documented in `TECLAS.txt`.

> **Note when rebuilding:** Back up `dist\ControlTV\keys\` before running `construir_exe.bat` (the build cleans the folder), then restore it afterward to keep pairing data.

## 🧩 Project Structure

- `main.py`: entry point and main application coordination.
- `remote_control.py`: basic remote control and connection handling.
- `full_remote.py`: full remote control view.
- `keyboard_mode.py`: text and key input mode from your computer.
- `ui_widgets.py`: custom UI widgets.
- `autostart.py`: autostart configuration.
- `keys/`: local storage for keys/session data (do not commit sensitive credentials).
- `TECLAS.txt`: key mapping reference.
- `construir_exe.bat`, `pyinstaller.json`, `pyproject.toml`: Windows executable build scripts and configuration.
- `.github/workflows/check.yml`: CI workflow checks.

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
