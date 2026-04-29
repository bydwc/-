"""
自定义文本编辑器
================

TextEdit 类 - 继承自 QTextEdit，添加 Ctrl+滚轮缩放功能和HTML锚点跳转功能。
"""

from PySide6.QtWidgets import QTextEdit, QApplication
from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QMouseEvent


class TextEdit(QTextEdit):
    """
    自定义文本编辑器

    继承自 QTextEdit，添加了：
    - Ctrl+滚轮缩放功能
    - HTML锚点跳转功能（点击目录跳转到对应章节）

    功能说明：
    ----------
    - 按住 Ctrl 键滚动鼠标滚轮：放大/缩小文本
    - 不按 Ctrl 键滚动：正常滚动页面
    - 点击HTML锚点链接（#xxx）：滚动到对应位置

    使用方法：
    ----------
    这个类可以像普通的 QTextEdit 一样使用：
        editor = TextEdit()
        editor.setPlainText("Hello World")
    """

    def __init__(self, parent=None):
        """
        初始化文本编辑器

        参数：
            parent: 父控件，默认为 None
        """
        super().__init__(parent)
        self._zoom = 0

    def wheelEvent(self, event):
        """
        鼠标滚轮事件处理

        当用户滚动鼠标滚轮时调用此方法。
        如果按住了 Ctrl 键，则缩放文本；否则正常滚动。

        参数：
            event: 滚轮事件对象，包含滚轮方向、按键状态等信息
        """
        modifiers = QApplication.keyboardModifiers()

        if modifiers == Qt.KeyboardModifier.ControlModifier:
            delta = event.angleDelta().y()

            if delta > 0:
                self.zoomIn(1)
            elif delta < 0:
                self.zoomOut(1)

            event.accept()
            return

        super().wheelEvent(event)

    def mousePressEvent(self, event: QMouseEvent):
        """
        鼠标按下事件处理

        处理HTML锚点链接的点击，实现文档内跳转。

        参数：
            event: 鼠标事件对象
        """
        if event.button() == Qt.MouseButton.LeftButton:
            pos = event.position().toPoint()
            anchor = self.anchorAt(pos)

            if anchor and anchor.startswith("#"):
                anchor_name = anchor[1:]
                self._scroll_to_anchor(anchor_name)
                event.accept()
                return

        super().mousePressEvent(event)

    def _scroll_to_anchor(self, anchor_name):
        """
        滚动到指定的锚点位置

        参数：
            anchor_name: 锚点名称（不含#号）
        """
        self.scrollToAnchor(anchor_name)
