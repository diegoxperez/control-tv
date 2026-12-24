"""Modo control: convierte el teclado de la PC en el control remoto del televisor (solo Windows)."""

import sys
from typing import Callable

from PyQt5.QtCore import QObject, Qt, pyqtSignal
from PyQt5.QtWidgets import QApplication, QLabel

# Combinacion para activar/desactivar: Ctrl + Alt + HOTKEY_VK.
# Para usar otra letra cambia el numero (0x54 = T). Los codigos de las letras son ord('A'), ord('B')...
HOTKEY_VK = ord('T')

# Tecla de Windows (codigo virtual) -> tecla del control. La lista para el usuario esta en TECLAS.txt
KEY_MAP = {
    0x26: 'DPAD_UP',
    0x28: 'DPAD_DOWN',
    0x25: 'DPAD_LEFT',
    0x27: 'DPAD_RIGHT',
    0x0D: 'DPAD_CENTER',  # Enter
    0x08: 'DEL',  # Borrar texto
    0x1B: 'BACK',  # Esc
    0x20: 'SPACE',
    # F1-F12 segun su dibujo: (tecla F, tecla multimedia que se envia con Fn)
    **dict.fromkeys((0x70, 0xAC), 'HOME'),  # F1 casa
    **dict.fromkeys((0x71, 0xB4), 'GUIDE'),  # F2 sobre
    **dict.fromkeys((0x72, 0xAA), 'SEARCH'),  # F3 lupa
    **dict.fromkeys((0x73, 0xB5), 'APP:https://music.youtube.com'),  # F4 nota musical
    **dict.fromkeys((0x74, 0xB3), 'MEDIA_PLAY_PAUSE'),  # F5
    **dict.fromkeys((0x75, 0xB1), 'MEDIA_PREVIOUS'),  # F6
    **dict.fromkeys((0x76, 0xB0), 'MEDIA_NEXT'),  # F7
    **dict.fromkeys((0x77, 0xAE), 'VOLUME_DOWN'),  # F8
    **dict.fromkeys((0x78, 0xAF), 'VOLUME_UP'),  # F9
    **dict.fromkeys((0x79, 0xAD), 'MUTE'),  # F10
    **dict.fromkeys((0x7A, 0xB6), 'TV_INPUT'),  # F11 pantalla
    **dict.fromkeys((0x7B, 0xB7), 'MENU'),  # F12 lista
    0x2D: 'INFO',  # Insert
    0x13: 'POWER',  # Pausa
    0x21: 'CHANNEL_UP',  # Re Pag
    0x22: 'CHANNEL_DOWN',  # Av Pag
    0xBC: 'COMMA',
    0xBE: 'PERIOD',
    0xBD: 'MINUS',
    0xC0: 'text:\u00f1',  # la enie en teclado espanol / latinoamericano
    **{code: chr(code) for code in range(ord('A'), ord('Z') + 1)},
    **{0x30 + n: str(n) for n in range(10)},  # numeros de arriba
    **{0x60 + n: str(n) for n in range(10)},  # teclado numerico
}

# Solo estas se repiten al dejar la tecla presionada
REPEATABLE = {'DPAD_UP', 'DPAD_DOWN', 'DPAD_LEFT', 'DPAD_RIGHT', 'VOLUME_UP', 'VOLUME_DOWN', 'DEL'}

VK_CONTROL, VK_ALT, VK_LWIN, VK_RWIN = 0x11, 0x12, 0x5B, 0x5C
KEY_DOWN_MESSAGES = (0x0100, 0x0104)  # WM_KEYDOWN, WM_SYSKEYDOWN


def _is_pressed(vk: int) -> bool:
    import ctypes

    return bool(ctypes.windll.user32.GetAsyncKeyState(vk) & 0x8000)


class KeyboardMode(QObject):
    send_key = pyqtSignal(str)
    toggle_requested = pyqtSignal()

    def __init__(self, is_pressed: Callable[[int], bool] = _is_pressed):
        super().__init__()
        self.active = False
        self._is_pressed = is_pressed
        self._held: set[int] = set()  # teclas que nos quedamos y aun no se sueltan
        self._listener = None

    def handle(self, vk: int, down: bool) -> bool:
        """Procesa una tecla. Devuelve True si NO debe llegar a la PC."""
        if not down:
            if vk in self._held:
                self._held.discard(vk)
                return True
            return False

        repeated = vk in self._held
        ctrl, alt = self._is_pressed(VK_CONTROL), self._is_pressed(VK_ALT)

        if vk == HOTKEY_VK and ctrl and alt:
            self._held.add(vk)
            if not repeated:
                self.toggle_requested.emit()
            return True

        # Con Ctrl, Alt o Windows presionados la PC funciona normal (Alt+Tab, etc.)
        if not self.active or vk not in KEY_MAP or ctrl or alt:
            return False
        if self._is_pressed(VK_LWIN) or self._is_pressed(VK_RWIN):
            return False

        self._held.add(vk)
        key = KEY_MAP[vk]
        if not repeated or key in REPEATABLE:
            self.send_key.emit(key)
        return True

    def start(self) -> bool:
        if sys.platform != 'win32':
            return False
        from pynput import keyboard

        def event_filter(msg, data):
            if self.handle(data.vkCode, msg in KEY_DOWN_MESSAGES):
                self._listener.suppress_event()

        self._listener = keyboard.Listener(win32_event_filter=event_filter)
        self._listener.start()
        return True

    def stop(self) -> None:
        if self._listener:
            self._listener.stop()


class Overlay(QLabel):
    """Aviso pequeno arriba de la pantalla. No roba el foco ni recibe clics."""

    def __init__(self):
        super().__init__(None)
        self.setWindowFlags(
            Qt.FramelessWindowHint
            | Qt.WindowStaysOnTopHint
            | Qt.Tool
            | Qt.WindowTransparentForInput
            | Qt.WindowDoesNotAcceptFocus
        )
        self.setAttribute(Qt.WA_ShowWithoutActivating)
        self.setStyleSheet('background: #FF6B3B; color: white; font-size: 14px; font-weight: bold; padding: 8px 18px;')
        self.setText('MODO TV activo  (Ctrl+Alt+T para salir)')

    def show_on_top(self) -> None:
        self.adjustSize()
        screen = QApplication.primaryScreen().availableGeometry()
        self.move(screen.center().x() - self.width() // 2, screen.top() + 8)
        self.show()
