"""Vista expandida: todos los botones del control fisico."""

from functools import partial

from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import QHBoxLayout, QPushButton, QVBoxLayout, QWidget

FULL_WIDTH = 340
NO_WIFI = 'Esta funcion no se puede enviar por WiFi'

# Cada boton: (texto, tecla, color). Tecla None = no existe en el control por WiFi
RED, GREEN, YELLOW, BLUE, GRAY = '#C0392B', '#1E8449', '#D4AC0D', '#2471A3', '#3A3B43'

TOP = [
    [('⏻', 'POWER', RED), None, ('SILENCIO', 'MUTE', GREEN)],
    [('1', '1'), ('2', '2'), ('3', '3')],
    [('4', '4'), ('5', '5'), ('6', '6')],
    [('7', '7'), ('8', '8'), ('9', '9')],
    [('DISPLAY', 'INFO'), ('0', '0'), ('⟲', 'LAST_CHANNEL')],
    [('P.MODE', None), ('S.MODE', None), ('MOUSE', None)],
]
DPAD = [
    [('MENU', 'MENU'), ('▲', 'DPAD_UP', GRAY), ('EXIT', 'BACK')],
    [('◀', 'DPAD_LEFT', GRAY), ('ENTER', 'DPAD_CENTER', GRAY), ('▶', 'DPAD_RIGHT', GRAY)],
    [('TEXT', 'TV_TELETEXT'), ('▼', 'DPAD_DOWN', GRAY), ('FAV', 'BOOKMARK')],
]
BOTTOM = [
    [('VOL +', 'VOLUME_UP', GRAY), ('SOURCE', 'TV_INPUT'), ('CH +', 'CHANNEL_UP', GRAY)],
    [('VOL −', 'VOLUME_DOWN', GRAY), ('EPG', 'GUIDE'), ('CH −', 'CHANNEL_DOWN', GRAY)],
    [('', 'PROG_RED', RED), ('', 'PROG_GREEN', GREEN), ('', 'PROG_YELLOW', YELLOW), ('', 'PROG_BLUE', BLUE)],
    [('⏯', 'MEDIA_PLAY_PAUSE'), ('⏪', 'MEDIA_REWIND'), ('⏩', 'MEDIA_FAST_FORWARD'), ('REC', 'MEDIA_RECORD')],
    [('■', 'MEDIA_STOP'), ('⏮', 'MEDIA_PREVIOUS'), ('⏭', 'MEDIA_NEXT'), ('TV/RAD', 'TV_RADIO_SERVICE')],
    [('SUBPAGE', None), ('SUBTITLE', 'CAPTIONS'), ('REVEAL', None), ('AUDIO', 'MEDIA_AUDIO_TRACK')],
    [
        ('Netflix', 'APP:https://www.netflix.com/title'),
        ('Disney+', 'APP:https://www.disneyplus.com'),
        ('YouTube', 'APP:https://www.youtube.com'),
        ('⌂', 'HOME'),
    ],
]


class FullRemote(QWidget):
    pressed_key = pyqtSignal(str)

    def __init__(self, height: int):
        super().__init__()
        self.buttons: list[QPushButton] = []
        rows = TOP + DPAD + BOTTOM
        spacing = 5
        button_height = max(20, min(36, (height - spacing * (len(rows) - 1)) // len(rows)))
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(spacing)
        for row in rows:
            line = QHBoxLayout()
            line.setSpacing(8)
            for spec in row:
                if spec is None:
                    line.addStretch(1)
                    continue
                line.addWidget(self._button(button_height, *spec), 1)
            layout.addLayout(line)
        layout.addStretch()

    def _button(self, height: int, text: str, key: str | None, color: str = '#2D2E35') -> QPushButton:
        button = QPushButton(text)
        button.setFixedHeight(height)
        button.setFocusPolicy(Qt.NoFocus)
        button.setCursor(Qt.PointingHandCursor)
        button.setStyleSheet(
            f'QPushButton {{ background: {color}; color: #E6E6EB; border: none; border-radius: {height // 2}px;'
            ' font-size: 11px; }'
            'QPushButton:pressed { background: #191A20; }'
            'QPushButton:disabled { color: #66666E; background: #27282E; }'
        )
        if key is None:
            button.setEnabled(False)
            button.setToolTip(NO_WIFI)
        else:
            button.clicked.connect(partial(self._emit, key))
            self.buttons.append(button)
        return button

    def _emit(self, key: str, _checked: bool = False) -> None:
        self.pressed_key.emit(key)
