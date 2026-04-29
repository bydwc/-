"""
编辑器标签页
============

EditorTab 类 - 每个标签页代表一个独立的文档编辑器。
"""

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QFileDialog,
    QMenu,
)
from PySide6.QtGui import QContextMenuEvent
from PySide6.QtCore import Qt, QPoint

from .text_edit import TextEdit
from .config import TAB_STOP_DISTANCE, MARKDOWN_EXTENSIONS

# 尝试导入 markdown 库
try:
    import markdown

    MARKDOWN_AVAILABLE = True
except ImportError:
    MARKDOWN_AVAILABLE = False


class EditorTab(QWidget):
    """
    编辑器标签页

    每个标签页代表一个独立的文档编辑器。
    当用户打开多个文件时，每个文件都在自己的标签页中。

    属性：
    ----------
    parent_window : Main
        主窗口的引用，用于访问主窗口的方法

    filename : str
        当前打开的文件路径
        - 空字符串表示新文档（未保存过）
        - 有值表示已保存的文件

    changes_saved : bool
        文档是否有未保存的修改
        - True: 已保存或未修改
        - False: 有未保存的修改

    is_markdown_file : bool
        当前文档是否是 Markdown 文件
        - True: 是 .md 或 .markdown 文件
        - False: 普通文件

    text : TextEdit
        文本编辑器控件
    """

    def __init__(self, parent, filepath=""):
        """
        初始化标签页

        参数：
            parent: 主窗口对象
            filepath: 要打开的文件路径，默认为空（新建文档）
        """
        super().__init__(parent)

        self.parent_window = parent
        self.filename = filepath
        self.changes_saved = True
        self.is_markdown_file = False

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.text = TextEdit()
        self.text.setTabStopDistance(TAB_STOP_DISTANCE)
        self.text.setAcceptDrops(True)
        self.text.textChanged.connect(self._on_text_changed)
        self.text.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.text.customContextMenuRequested.connect(self._show_context_menu)
        layout.addWidget(self.text)

        if filepath:
            self._load_file(filepath)

    def _load_file(self, path):
        """
        加载文件到编辑器

        参数：
            path: 文件的完整路径
        """
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()

        if path.endswith(".md") or path.endswith(".markdown"):
            self.is_markdown_file = True
            if MARKDOWN_AVAILABLE:
                html = markdown.markdown(content, extensions=MARKDOWN_EXTENSIONS)
                self.text.setHtml(html)
            else:
                self.text.setPlainText(content)
        else:
            self.text.setHtml(content)

        self.changes_saved = True

    def _on_text_changed(self):
        """文本改变事件处理"""
        self.changes_saved = False

    def _show_context_menu(self, pos):
        """
        显示右键菜单

        参数：
            pos: 鼠标点击位置（相对于编辑器）
        """
        cursor = self.text.textCursor()
        tbl = cursor.currentTable()

        if not tbl:
            self.text.contextMenuEvent(
                QContextMenuEvent(QContextMenuEvent.Reason.Mouse, QPoint())
            )
            return

        menu = QMenu(self)
        menu.addAction("添加行", lambda: tbl.appendRows(1))
        menu.addAction("添加列", lambda: tbl.appendColumns(1))
        menu.addSeparator()
        menu.addAction("删除行", lambda: tbl.removeRows(tbl.cellAt(cursor).row(), 1))
        menu.addAction(
            "删除列", lambda: tbl.removeColumns(tbl.cellAt(cursor).column(), 1)
        )
        menu.addSeparator()
        menu.addAction("插入行", lambda: tbl.insertRows(tbl.cellAt(cursor).row(), 1))
        menu.addAction(
            "插入列", lambda: tbl.insertColumns(tbl.cellAt(cursor).column(), 1)
        )
        menu.addSeparator()

        merge = menu.addAction("合并单元格", lambda: tbl.mergeCells(cursor))
        merge.setEnabled(cursor.hasSelection())

        cell = tbl.cellAt(cursor)
        split = menu.addAction(
            "拆分单元格", lambda: tbl.splitCell(cell.row(), cell.column(), 1, 1)
        )
        split.setEnabled(cell.rowSpan() > 1 or cell.columnSpan() > 1)

        menu.exec(self.text.mapToGlobal(pos))

    def get_title(self):
        """
        获取标签页标题

        返回：
            str: 标签页显示的标题
        """
        if self.filename:
            name = self.filename.split("/")[-1].split("\\")[-1]
        else:
            name = "未命名"

        return name if self.changes_saved else f"{name} *"

    def save(self):
        """
        保存文件

        返回：
            bool: 保存成功返回 True，取消保存返回 False
        """
        if not self.filename:
            path, _ = QFileDialog.getSaveFileName(
                self.parent_window,
                "保存文件",
                "",
                "Writer文档 (*.writer);;Markdown (*.md);;所有文件 (*)",
            )
            if not path:
                return False
            self.filename = path
            if path.endswith(".md") or path.endswith(".markdown"):
                self.is_markdown_file = True

        with open(self.filename, "w", encoding="utf-8") as f:
            if self.is_markdown_file:
                f.write(self.text.document().toMarkdown())
            else:
                f.write(self.text.toHtml())

        self.changes_saved = True
        return True
