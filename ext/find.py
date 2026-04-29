"""
查找替换对话框模块
==================

这个模块实现了查找和替换功能。

功能：
- 查找文本：在文档中查找指定的文本
- 替换文本：替换当前选中的文本
- 全部替换：替换文档中所有匹配的文本
- 普通模式：按字面文本查找
- 正则表达式模式：使用正则表达式查找
- 选项：区分大小写、整词匹配

模块包含：
- Find: 查找替换对话框类
"""

import re
from PySide6.QtWidgets import (
    QPushButton,
    QRadioButton,
    QTextEdit,
    QLabel,
    QCheckBox,
    QGridLayout,
    QWidget,
)
from PySide6.QtGui import QTextCursor
from .base_dialog import BaseDialog


# ============================================================================
# 查找替换对话框类
# ============================================================================


class Find(BaseDialog):
    """
    查找替换对话框

    提供文本查找和替换功能，支持普通模式和正则表达式模式。

    继承自：
        BaseDialog: 对话框基类

    属性：
        lastMatch: 上一次匹配的结果，用于实现"查找下一个"功能
        findField: 查找输入框
        replaceField: 替换输入框
        normalRadio: 普通模式单选按钮
        regexRadio: 正则表达式模式单选按钮
        caseSens: 区分大小写复选框
        wholeWords: 整词匹配复选框
    """

    def __init__(self, parent=None):
        """
        初始化查找对话框

        参数：
            parent: 父窗口，默认为 None
        """
        super().__init__(parent, "查找和替换")
        self.lastMatch = None  # 存储上一次匹配的位置
        self._setup_content()

    def _setup_content(self):
        """
        设置对话框内容

        创建查找替换对话框的所有界面元素：
        - 查找输入框
        - 替换输入框
        - 查找/替换/全部替换按钮
        - 模式选择（普通/正则）
        - 选项复选框
        """
        # 使用网格布局
        layout = QGridLayout(self._content_widget)
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(8)

        # 查找按钮
        findButton = QPushButton("查找")
        findButton.clicked.connect(self._find)

        # 替换按钮
        replaceButton = QPushButton("替换")
        replaceButton.clicked.connect(self._replace)

        # 全部替换按钮
        allButton = QPushButton("替换全部")
        allButton.clicked.connect(self._replace_all)

        # 普通模式单选按钮
        self.normalRadio = QRadioButton("普通")
        self.normalRadio.toggled.connect(self._normal_mode)

        # 正则表达式模式单选按钮
        self.regexRadio = QRadioButton("正则")
        self.regexRadio.toggled.connect(self._regex_mode)

        # 查找输入框
        self.findField = QTextEdit()
        self.findField.setFixedHeight(50)

        # 替换输入框
        self.replaceField = QTextEdit()
        self.replaceField.setFixedHeight(50)

        # 选项标签
        optionsLabel = QLabel("选项: ")

        # 区分大小写复选框
        self.caseSens = QCheckBox("区分大小写")

        # 整词匹配复选框
        self.wholeWords = QCheckBox("整词匹配")

        # 添加控件到布局
        # 第0行：查找输入框（跨4列）
        layout.addWidget(self.findField, 0, 0, 1, 4)

        # 第1行：查找按钮、模式选择
        layout.addWidget(self.normalRadio, 1, 2)
        layout.addWidget(self.regexRadio, 1, 3)
        layout.addWidget(findButton, 1, 0, 1, 2)

        # 第2行：替换输入框
        layout.addWidget(self.replaceField, 2, 0, 1, 4)

        # 第3行：替换按钮
        layout.addWidget(replaceButton, 3, 0, 1, 2)
        layout.addWidget(allButton, 3, 2, 1, 2)

        # 第4行：间隔
        spacer = QWidget()
        spacer.setFixedSize(0, 10)
        layout.addWidget(spacer, 4, 0)

        # 第5行：选项
        layout.addWidget(optionsLabel, 5, 0)
        layout.addWidget(self.caseSens, 5, 1)
        layout.addWidget(self.wholeWords, 5, 2)

        # 默认选择普通模式
        self.normalRadio.setChecked(True)

        # 设置对话框固定大小
        self.setFixedSize(380, 300)

    def apply_theme(self, theme_data):
        """
        应用主题样式

        设置对话框中所有控件的样式，包括输入框、按钮、单选按钮和复选框。

        参数：
            theme_data: 主题配置字典
        """
        super().apply_theme(theme_data)

        # 获取主题颜色
        text_bg = theme_data.get("text_bg", "#ffffff")
        text_color = theme_data.get("text_color", "#333333")
        accent = theme_data.get("accent", "#8e7aa8")
        text_color_main = theme_data.get("title_bar_text", "#4a3f5c")
        button_hover = theme_data.get("button_hover", "#c4b0d0")

        # 生成完整的样式表
        style = f"""
            /* 文本输入框样式 */
            QTextEdit {{
                background-color: {text_bg};
                color: {text_color};
                border: 1px solid {accent};
                border-radius: 8px;
                padding: 5px;
            }}
            QTextEdit:focus {{
                border: 1px solid {button_hover};
            }}
            
            /* 按钮样式 */
            QPushButton {{
                background-color: {accent};
                color: white;
                border: none;
                border-radius: 5px;
                padding: 8px 16px;
            }}
            QPushButton:hover {{
                background-color: {button_hover};
            }}
            
            /* 单选按钮样式 */
            QRadioButton {{
                color: {text_color_main};
                spacing: 8px;
            }}
            QRadioButton::indicator {{
                width: 18px;
                height: 18px;
                border: 2px solid {accent};
                border-radius: 9px;
                background-color: {text_bg};
            }}
            QRadioButton::indicator:hover {{
                border: 2px solid {button_hover};
            }}
            QRadioButton::indicator:checked {{
                border: 2px solid {accent};
                background-color: qradialgradient(cx:0.5, cy:0.5, radius:0.35, fx:0.5, fy:0.5, stop:0 {accent}, stop:0.4 {accent}, stop:0.5 {text_bg});
            }}
            QRadioButton::indicator:checked:hover {{
                border: 2px solid {button_hover};
                background-color: qradialgradient(cx:0.5, cy:0.5, radius:0.35, fx:0.5, fy:0.5, stop:0 {button_hover}, stop:0.4 {button_hover}, stop:0.5 {text_bg});
            }}
            
            /* 复选框样式 */
            QCheckBox {{
                color: {text_color_main};
                spacing: 8px;
            }}
            QCheckBox::indicator {{
                width: 18px;
                height: 18px;
                border: 2px solid {accent};
                border-radius: 4px;
                background-color: {text_bg};
            }}
            QCheckBox::indicator:hover {{
                border: 2px solid {button_hover};
            }}
            QCheckBox::indicator:checked {{
                background-color: {accent};
                border: 2px solid {accent};
            }}
            QCheckBox::indicator:checked:hover {{
                background-color: {button_hover};
                border: 2px solid {button_hover};
            }}
            
            /* 滚动条样式 */
            QScrollBar:vertical {{
                background: transparent;
                width: 8px;
                margin: 0;
            }}
            QScrollBar::handle:vertical {{
                background: {accent};
                min-height: 20px;
                border-radius: 4px;
                margin: 1px;
            }}
            QScrollBar::handle:vertical:hover {{
                background: {button_hover};
            }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0;
            }}
            QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{
                background: transparent;
            }}
        """
        self._content_widget.setStyleSheet(style)

    def _find(self):
        """
        查找文本

        根据当前模式（普通/正则）和选项查找文本。
        找到后会选中匹配的文本。
        """
        # 获取文档内容和查找内容
        current = self.parent.current_text()
        if not current:
            return
        text = current.toPlainText()
        query = self.findField.toPlainText()

        if not query:
            return

        # 普通模式查找
        if self.normalRadio.isChecked():
            # 计算起始位置（从上一次匹配位置之后开始）
            start = self.lastMatch.start() + 1 if self.lastMatch else 0

            # 根据是否区分大小写进行查找
            if self.caseSens.isChecked():
                pos = text.find(query, start)
            else:
                pos = text.lower().find(query.lower(), start)

            if pos >= 0:
                # 找到了，选中匹配文本
                self._move_cursor(pos, pos + len(query))
                # 记录这次匹配的位置
                self.lastMatch = type(
                    "Match",
                    (),
                    {
                        "start": lambda self, p=pos, l=len(query): p,
                        "end": lambda self, p=pos, l=len(query): p + l,
                    },
                )()
            else:
                # 没找到，重置并移动到末尾
                self.lastMatch = None
                current = self.parent.current_text()
                if current:
                    current.moveCursor(QTextCursor.MoveOperation.End)

        # 正则表达式模式查找
        else:
            # 如果启用了整词匹配，在正则表达式前后添加边界
            if self.wholeWords.isChecked():
                query = r"\W" + query + r"\W"

            # 编译正则表达式
            flags = 0 if self.caseSens.isChecked() else re.I  # re.I 表示忽略大小写
            pattern = re.compile(query, flags)

            # 计算起始位置
            start = self.lastMatch.start() + 1 if self.lastMatch else 0

            # 执行查找
            self.lastMatch = pattern.search(text, start)

            if self.lastMatch:
                s = self.lastMatch.start()
                e = self.lastMatch.end()

                # 如果是整词匹配，需要调整边界（去掉前后添加的边界字符）
                if self.wholeWords.isChecked():
                    s += 1
                    e -= 1

                self._move_cursor(s, e)
            else:
                current = self.parent.current_text()
                if current:
                    current.moveCursor(QTextCursor.MoveOperation.End)

    def _replace(self):
        """
        替换当前选中的文本

        将当前选中的文本替换为替换输入框中的内容。
        """
        current = self.parent.current_text()
        if not current:
            return
        cursor = current.textCursor()

        # 只有在有匹配且文本被选中时才替换
        if self.lastMatch and cursor.hasSelection():
            cursor.insertText(self.replaceField.toPlainText())
            current.setTextCursor(cursor)

    def _replace_all(self):
        """
        替换所有匹配的文本

        循环查找并替换，直到没有匹配为止。
        """
        self.lastMatch = None
        self._find()

        while self.lastMatch:
            self._replace()
            self._find()

    def _regex_mode(self):
        """
        切换到正则表达式模式

        在正则表达式模式下，禁用区分大小写和整词匹配选项。
        """
        self.caseSens.setChecked(False)
        self.wholeWords.setChecked(False)
        self.caseSens.setEnabled(False)
        self.wholeWords.setEnabled(False)

    def _normal_mode(self):
        """
        切换到普通模式

        在普通模式下，启用区分大小写和整词匹配选项。
        """
        self.caseSens.setEnabled(True)
        self.wholeWords.setEnabled(True)

    def _move_cursor(self, start, end):
        """
        移动光标并选中文本

        将光标移动到指定位置并选中从 start 到 end 的文本。

        参数：
            start: 选择起始位置
            end: 选择结束位置
        """
        current = self.parent.current_text()
        if not current:
            return
        cursor = current.textCursor()
        cursor.setPosition(start)
        cursor.movePosition(
            QTextCursor.MoveOperation.Right,
            QTextCursor.MoveMode.KeepAnchor,  # 保持锚点，实现选择
            end - start,
        )
        current.setTextCursor(cursor)
