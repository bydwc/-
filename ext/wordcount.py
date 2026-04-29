"""
字数统计对话框模块
==================

这个模块实现了字数统计功能。

功能：
- 统计当前选择的字数和字符数
- 统计整个文档的总字数和总字符数

模块包含：
- WordCount: 字数统计对话框类
"""

from PySide6.QtWidgets import QLabel, QGridLayout, QWidget
from .base_dialog import BaseDialog


# ============================================================================
# 字数统计对话框类
# ============================================================================


class WordCount(BaseDialog):
    """
    字数统计对话框

    显示当前选择和整个文档的字数、字符数统计。

    继承自：
        BaseDialog: 对话框基类

    属性：
        currentWords: 当前选择的字数标签
        currentSymbols: 当前选择的字符数标签
        totalWords: 总字数标签
        totalSymbols: 总字符数标签

    统计说明：
        字数：按空格分割后的单词数（对于中文可能不准确）
        字符数：所有字符的总数（包括空格、换行等）
    """

    def __init__(self, parent=None):
        """
        初始化字数统计对话框

        参数：
            parent: 父窗口，默认为 None
        """
        super().__init__(parent, "字数统计")
        self._setup_content()

    def _setup_content(self):
        """
        设置对话框内容

        创建显示统计数据的界面元素：
        - 当前选择区域
            - 字数
            - 字符数
        - 总计区域
            - 总字数
            - 总字符数
        """
        # 使用网格布局
        layout = QGridLayout(self._content_widget)
        layout.setContentsMargins(15, 15, 15, 15)

        # 当前选择部分
        currentLabel = QLabel("当前选择")
        currentLabel.setStyleSheet("font-weight: bold; font-size: 14px;")

        currentWordsLabel = QLabel("字数: ")
        currentSymbolsLabel = QLabel("字符数: ")

        self.currentWords = QLabel("0")
        self.currentSymbols = QLabel("0")

        # 总计部分
        totalLabel = QLabel("总计")
        totalLabel.setStyleSheet("font-weight: bold; font-size: 14px;")

        totalWordsLabel = QLabel("字数: ")
        totalSymbolsLabel = QLabel("字符数: ")

        self.totalWords = QLabel("0")
        self.totalSymbols = QLabel("0")

        # 添加控件到布局
        # 当前选择部分
        layout.addWidget(currentLabel, 0, 0)
        layout.addWidget(currentWordsLabel, 1, 0)
        layout.addWidget(self.currentWords, 1, 1)
        layout.addWidget(currentSymbolsLabel, 2, 0)
        layout.addWidget(self.currentSymbols, 2, 1)

        # 间隔
        spacer = QWidget()
        spacer.setFixedSize(0, 10)
        layout.addWidget(spacer, 3, 0)

        # 总计部分
        layout.addWidget(totalLabel, 4, 0)
        layout.addWidget(totalWordsLabel, 5, 0)
        layout.addWidget(self.totalWords, 5, 1)
        layout.addWidget(totalSymbolsLabel, 6, 0)
        layout.addWidget(self.totalSymbols, 6, 1)

        # 设置对话框固定大小
        self.setFixedSize(200, 220)

    def getText(self):
        """
        获取并统计文本

        统计当前选择和整个文档的字数、字符数，并更新显示。
        这个方法需要在显示对话框之前调用。
        """
        # 获取当前选择的文本
        text = self.parent.current_text().textCursor().selectedText()

        # 统计当前选择的字数（按空格分割）
        self.currentWords.setText(str(len(text.split())))

        # 统计当前选择的字符数
        self.currentSymbols.setText(str(len(text)))

        # 获取整个文档的文本
        text = self.parent.current_text().toPlainText()

        # 统计总字数
        self.totalWords.setText(str(len(text.split())))

        # 统计总字符数
        self.totalSymbols.setText(str(len(text)))
