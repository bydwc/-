"""
插入表格对话框模块
==================

这个模块实现了插入表格功能。

功能：
- 设置表格行数和列数
- 设置单元格间距（单元格之间的距离）
- 设置单元格填充（单元格边框与内容的距离）

模块包含：
- Table: 插入表格对话框类
"""

from PySide6.QtWidgets import QLabel, QSpinBox, QPushButton, QGridLayout, QMessageBox
from PySide6.QtGui import QTextTableFormat
from .base_dialog import BaseDialog


# ============================================================================
# 插入表格对话框类
# ============================================================================


class Table(BaseDialog):
    """
    插入表格对话框

    允许用户设置表格参数并插入到文档中。

    继承自：
        BaseDialog: 对话框基类

    属性：
        rows: 行数输入框
        cols: 列数输入框
        space: 单元格间距输入框
        pad: 单元格填充输入框
    """

    def __init__(self, parent=None):
        """
        初始化表格对话框

        参数：
            parent: 父窗口，默认为 None
        """
        super().__init__(parent, "插入表格")
        self._setup_content()

    def _setup_content(self):
        """
        设置对话框内容

        创建表格参数设置的界面元素：
        - 行数输入
        - 列数输入
        - 单元格间距输入
        - 单元格填充输入
        - 插入按钮
        """
        # 使用网格布局
        layout = QGridLayout(self._content_widget)
        layout.setContentsMargins(15, 15, 15, 15)

        # 行数标签和输入框
        rowsLabel = QLabel("行数:")
        self.rows = QSpinBox()

        # 列数标签和输入框
        colsLabel = QLabel("列数:")
        self.cols = QSpinBox()

        # 单元格间距标签和输入框
        # 间距是指单元格之间的距离
        spaceLabel = QLabel("单元格间距:")
        self.space = QSpinBox()

        # 单元格填充标签和输入框
        # 填充是指单元格边框与内容之间的距离
        padLabel = QLabel("单元格填充:")
        self.pad = QSpinBox()
        self.pad.setValue(10)  # 默认填充为 10 像素

        # 插入按钮
        insertButton = QPushButton("插入")
        insertButton.clicked.connect(self._insert)

        # 添加控件到布局
        layout.addWidget(rowsLabel, 0, 0)
        layout.addWidget(self.rows, 0, 1)
        layout.addWidget(colsLabel, 1, 0)
        layout.addWidget(self.cols, 1, 1)
        layout.addWidget(padLabel, 2, 0)
        layout.addWidget(self.pad, 2, 1)
        layout.addWidget(spaceLabel, 3, 0)
        layout.addWidget(self.space, 3, 1)
        layout.addWidget(insertButton, 4, 0, 1, 2)  # 跨两列

        # 设置对话框固定大小
        self.setFixedSize(220, 180)

    def _insert(self):
        """
        插入表格

        根据用户设置的参数在光标位置插入表格。
        """
        # 获取当前文本光标
        cursor = self.parent.current_text().textCursor()

        # 获取用户输入的参数
        rows = self.rows.value()
        cols = self.cols.value()

        # 验证参数
        if not rows or not cols:
            QMessageBox.warning(self, "参数错误", "行数和列数不能为零!")
            return

        # 获取填充和间距
        padding = self.pad.value()
        space = self.space.value()

        # 创建表格格式
        fmt = QTextTableFormat()
        fmt.setCellPadding(padding)  # 设置单元格填充
        fmt.setCellSpacing(space)  # 设置单元格间距

        # 在光标位置插入表格
        cursor.insertTable(rows, cols, fmt)

        # 关闭对话框
        self.close()
