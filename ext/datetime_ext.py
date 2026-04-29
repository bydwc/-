"""
插入日期时间对话框模块
======================

这个模块实现了插入日期时间的功能。

功能：
- 提供多种日期时间格式供选择
- 在光标位置插入格式化的日期时间

模块包含：
- DateTime: 插入日期时间对话框类
"""

from PySide6.QtWidgets import QComboBox, QPushButton, QGridLayout
from time import strftime
from .base_dialog import BaseDialog


# ============================================================================
# 插入日期时间对话框类
# ============================================================================


class DateTime(BaseDialog):
    """
    插入日期时间对话框

    允许用户选择日期时间格式并插入到文档中。

    继承自：
        BaseDialog: 对话框基类

    属性：
        formats: 预定义的日期时间格式列表
        box: 格式选择下拉框

    日期时间格式说明：
        %Y: 四位年份（如 2024）
        %m: 两位月份（01-12）
        %d: 两位日期（01-31）
        %H: 24小时制小时（00-23）
        %M: 分钟（00-59）
        %A: 星期几的全名（如 Monday）
        %B: 月份的全名（如 January）
        %x: 本地日期表示
        %X: 本地时间表示
    """

    def __init__(self, parent=None):
        """
        初始化日期时间对话框

        参数：
            parent: 父窗口，默认为 None
        """
        super().__init__(parent, "插入日期时间")

        # 预定义的日期时间格式
        self.formats = [
            "%Y年%m月%d日",  # 中文格式：2024年01月01日
            "%Y年%m月%d日 %H:%M",  # 中文格式：2024年01月01日 12:30
            "%A, %d. %B %Y %H:%M",  # 英文格式：Monday, 01. January 2024 12:30
            "%A, %d. %B %Y",  # 英文格式（无时间）：Monday, 01. January 2024
            "%d. %B %Y %H:%M",  # 欧洲格式：01. January 2024 12:30
            "%d.%m.%Y %H:%M",  # 数字格式：01.01.2024 12:30
            "%d. %B %Y",  # 欧洲格式（无时间）：01. January 2024
            "%d %m %Y",  # 纯数字：01 01 2024
            "%d.%m.%Y",  # 点分隔：01.01.2024
            "%x",  # 本地日期：根据系统设置
            "%X",  # 本地时间：根据系统设置
            "%H:%M",  # 仅时间：12:30
        ]

        self._setup_content()

    def _setup_content(self):
        """
        设置对话框内容

        创建格式选择下拉框和操作按钮。
        """
        # 使用网格布局
        layout = QGridLayout(self._content_widget)
        layout.setContentsMargins(15, 15, 15, 15)

        # 格式选择下拉框
        self.box = QComboBox()

        # 为每种格式生成当前时间的示例并添加到下拉框
        for fmt in self.formats:
            self.box.addItem(strftime(fmt))

        # 插入按钮
        insert = QPushButton("插入")
        insert.clicked.connect(self._insert)

        # 取消按钮
        cancel = QPushButton("取消")
        cancel.clicked.connect(self.close)

        # 添加控件到布局
        layout.addWidget(self.box, 0, 0, 1, 2)  # 跨两列
        layout.addWidget(insert, 1, 0)
        layout.addWidget(cancel, 1, 1)

        # 设置对话框固定大小
        self.setFixedSize(400, 120)

    def _insert(self):
        """
        插入日期时间

        根据用户选择的格式生成当前日期时间字符串，
        并插入到文档的光标位置。
        """
        # 获取当前文本光标
        cursor = self.parent.current_text().textCursor()

        # 获取用户选择的格式并生成日期时间字符串
        datetime = strftime(self.formats[self.box.currentIndex()])

        # 在光标位置插入日期时间
        cursor.insertText(datetime)

        # 关闭对话框
        self.close()
