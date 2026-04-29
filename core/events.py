"""
事件处理器
==========

包含窗口的事件处理方法。
"""

from PySide6.QtCore import QEvent
from PySide6.QtGui import QDragEnterEvent, QDropEvent
from PySide6.QtWidgets import QFileDialog

from .config import (
    SUPPORTED_FORMATS,
    RESIZE_MARGIN,
    TITLE_BAR_HEIGHT,
)


class EventHandler:
    """
    事件处理器混入类

    这个类包含窗口的事件处理方法，通过多重继承混入到 Main 类中。
    """

    def _update_cursor_position(self):
        """更新光标位置显示"""
        text = self.current_text()
        if text:
            c = text.textCursor()
            self.statusBar().showMessage(
                f"行: {c.blockNumber() + 1} | 列: {c.columnNumber()}"
            )

    def changeEvent(self, event):
        """
        窗口状态变化事件

        处理窗口最小化、最大化等状态变化。
        """
        if event.type() == QEvent.Type.WindowStateChange:
            if self.isMinimized():
                self.title_bar.max_btn.setText("□")
        super().changeEvent(event)

    def showEvent(self, event):
        """
        窗口显示事件

        在窗口首次显示时设置 Windows 窗口样式。
        """
        super().showEvent(event)

        try:
            import ctypes

            hwnd = int(self.winId())
            GWL_STYLE = -16
            WS_SYSMENU = 0x00080000
            WS_MINIMIZEBOX = 0x00020000
            WS_MAXIMIZEBOX = 0x00010000

            style = ctypes.windll.user32.GetWindowLongW(hwnd, GWL_STYLE)
            style |= WS_SYSMENU | WS_MINIMIZEBOX | WS_MAXIMIZEBOX
            ctypes.windll.user32.SetWindowLongW(hwnd, GWL_STYLE, style)

            SWP_FRAMECHANGED = 0x0020
            SWP_NOMOVE = 0x0002
            SWP_NOSIZE = 0x0001
            SWP_NOZORDER = 0x0004
            ctypes.windll.user32.SetWindowPos(
                hwnd,
                0,
                0,
                0,
                0,
                0,
                SWP_FRAMECHANGED | SWP_NOMOVE | SWP_NOSIZE | SWP_NOZORDER,
            )

            from PySide6.QtGui import QIcon

            self.setWindowIcon(QIcon("素材/favicon (2).ico"))
        except Exception:
            pass

    def closeEvent(self, event):
        """
        窗口关闭事件

        检查所有标签页是否有未保存的修改。
        """
        unsaved_tabs = []
        for i in range(self.tab_widget.count()):
            tab = self.tab_widget.widget(i)
            if not tab.changes_saved:
                unsaved_tabs.append((i, tab))

        if not unsaved_tabs:
            self._save_geometry()
            event.accept()
            return

        from ext import close_dialog

        dlg = close_dialog.CloseConfirmDialog(self)
        dlg.exec()

        if dlg.result == "save":
            for i, tab in unsaved_tabs:
                tab.save()
            self._save_geometry()
            event.accept()
        elif dlg.result == "discard":
            self._save_geometry()
            event.accept()
        else:
            event.ignore()

    def nativeEvent(self, event_type, message):
        """
        处理 Windows 原生事件

        实现无边框窗口的边缘拖拽调整大小功能。
        """
        if event_type == b"windows_generic_MSG" or event_type == b"windows_MSG":
            import ctypes

            msg = ctypes.cast(int(message), ctypes.POINTER(ctypes.c_ulong * 6)).contents

            WM_NCHITTEST = 0x0084
            if msg[1] == WM_NCHITTEST:
                x = ctypes.c_short.from_address(int(message) + 48).value
                y = ctypes.c_short.from_address(int(message) + 50).value

                rect = self.rect()
                m = RESIZE_MARGIN

                on_left = x < m
                on_right = x > rect.width() - m
                on_top = y < m
                on_bottom = y > rect.height() - m

                if on_top and on_left:
                    return True, 13
                elif on_top and on_right:
                    return True, 14
                elif on_bottom and on_left:
                    return True, 16
                elif on_bottom and on_right:
                    return True, 17
                elif on_left:
                    return True, 10
                elif on_right:
                    return True, 11
                elif on_top:
                    return True, 12
                elif on_bottom:
                    return True, 15
                elif y < TITLE_BAR_HEIGHT:
                    return True, 2

        return False, 0

    def dragEnterEvent(self, event: QDragEnterEvent):
        """拖拽进入事件"""
        if event.mimeData().hasUrls():
            event.acceptProposedAction()

    def dropEvent(self, event: QDropEvent):
        """拖拽放下事件"""
        for url in event.mimeData().urls():
            path = url.toLocalFile()
            if path and any(path.endswith(ext) for ext in SUPPORTED_FORMATS.values()):
                self._open_file(path)
