"""
文本格式化
==========

包含文本格式化相关功能：粗体、斜体、颜色、对齐、缩进等。
"""

from PySide6.QtWidgets import QColorDialog
from PySide6.QtGui import QFont, QTextCharFormat, QTextCursor
from PySide6.QtCore import Qt


class TextFormat:
    """
    文本格式化混入类

    包含文本格式化相关的方法。
    """

    def _set_font_family(self, font):
        """设置字体"""
        self.current_text().setCurrentFont(font)

    def font_color(self):
        """设置字体颜色"""
        color = QColorDialog.getColor()
        self.current_text().setTextColor(color)

    def highlight(self):
        """设置背景颜色（高亮）"""
        color = QColorDialog.getColor()
        self.current_text().setTextBackgroundColor(color)

    def bold(self):
        """切换粗体"""
        text = self.current_text()
        text.setFontWeight(
            QFont.Bold if text.fontWeight() == QFont.Normal else QFont.Normal
        )

    def italic(self):
        """切换斜体"""
        self.current_text().setFontItalic(not self.current_text().fontItalic())

    def underline(self):
        """切换下划线"""
        self.current_text().setFontUnderline(not self.current_text().fontUnderline())

    def strike(self):
        """切换删除线"""
        fmt = self.current_text().currentCharFormat()
        fmt.setFontStrikeOut(not fmt.fontStrikeOut())
        self.current_text().setCurrentCharFormat(fmt)

    def super_script(self):
        """切换上标"""
        self._toggle_vertical_align(QTextCharFormat.AlignSuperScript)

    def sub_script(self):
        """切换下标"""
        self._toggle_vertical_align(QTextCharFormat.AlignSubScript)

    def _toggle_vertical_align(self, target):
        """切换垂直对齐"""
        fmt = self.current_text().currentCharFormat()
        fmt.setVerticalAlignment(
            target
            if fmt.verticalAlignment() == QTextCharFormat.AlignNormal
            else QTextCharFormat.AlignNormal
        )
        self.current_text().setCurrentCharFormat(fmt)

    def align_left(self):
        """左对齐"""
        self.current_text().setAlignment(Qt.AlignLeft)

    def align_right(self):
        """右对齐"""
        self.current_text().setAlignment(Qt.AlignRight)

    def align_center(self):
        """居中对齐"""
        self.current_text().setAlignment(Qt.AlignCenter)

    def align_justify(self):
        """两端对齐"""
        self.current_text().setAlignment(Qt.AlignJustify)

    def indent(self):
        """增加缩进"""
        cursor = self.current_text().textCursor()

        if cursor.hasSelection():
            temp = cursor.blockNumber()
            cursor.setPosition(cursor.anchor())
            diff = cursor.blockNumber() - temp
            direction = (
                QTextCursor.MoveOperation.Up
                if diff > 0
                else QTextCursor.MoveOperation.Down
            )
            for _ in range(abs(diff) + 1):
                cursor.movePosition(QTextCursor.MoveOperation.StartOfLine)
                cursor.insertText("\t")
                cursor.movePosition(direction)
        else:
            cursor.insertText("\t")

    def dedent(self):
        """减少缩进"""
        cursor = self.current_text().textCursor()

        if cursor.hasSelection():
            temp = cursor.blockNumber()
            cursor.setPosition(cursor.anchor())
            diff = cursor.blockNumber() - temp
            direction = (
                QTextCursor.MoveOperation.Up
                if diff > 0
                else QTextCursor.MoveOperation.Down
            )
            for _ in range(abs(diff) + 1):
                self._remove_indent(cursor)
                cursor.movePosition(direction)
        else:
            self._remove_indent(cursor)

    def _remove_indent(self, cursor):
        """移除一行的缩进"""
        cursor.movePosition(QTextCursor.MoveOperation.StartOfLine)
        line = cursor.block().text()

        if line.startswith("\t"):
            cursor.deleteChar()
        else:
            for _ in range(min(8, len(line))):
                if not line.startswith(" "):
                    break
                cursor.deleteChar()
