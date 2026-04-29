"""
关闭确认对话框模块
==================

这个模块实现了关闭窗口时的确认对话框。

什么时候需要确认？
- 当文档有未保存的修改时
- 用户点击关闭按钮或尝试关闭窗口时

对话框提供三个选项：
- 保存：保存文档后关闭
- 不保存：放弃修改并关闭
- 取消：取消关闭操作

模块包含：
- CloseConfirmDialog: 关闭确认对话框类
"""

from PySide6.QtWidgets import QLabel, QPushButton, QHBoxLayout, QVBoxLayout, QWidget
from PySide6.QtGui import QIcon
from .base_dialog import BaseDialog


# ============================================================================
# 关闭确认对话框类
# ============================================================================


class CloseConfirmDialog(BaseDialog):
    """
    关闭确认对话框

    当用户尝试关闭有未保存修改的文档时显示此对话框。

    继承自：
        BaseDialog: 对话框基类

    属性：
        result: 用户的选择结果
            - "save": 保存
            - "discard": 不保存
            - "cancel": 取消
            - None: 未做选择
    """

    def __init__(self, parent=None):
        """
        初始化关闭确认对话框

        参数：
            parent: 父窗口，默认为 None
        """
        super().__init__(parent, "关闭")
        self.result = None  # 存储用户的选择
        self._setup_content()  # 设置内容区域

    def _setup_content(self):
        """
        设置对话框内容

        创建对话框的界面元素：
        - 警告图标
        - 提示文本
        - 三个操作按钮
        """
        # 内容区域布局
        layout = QVBoxLayout(self._content_widget)
        layout.setContentsMargins(20, 20, 20, 20)  # 四周边距
        layout.setSpacing(15)  # 元素间距

        # 警告图标
        icon_label = QLabel()
        icon_label.setPixmap(QIcon("素材/警告.png").pixmap(48, 48))
        icon_label.setStyleSheet("background-color: transparent;")

        # 主标题
        text_label = QLabel("文档已修改")
        text_label.setStyleSheet(
            "font-size: 16px; font-weight: bold; background-color: transparent;"
        )

        # 提示信息
        info_label = QLabel("是否保存更改?")
        info_label.setStyleSheet("background-color: transparent;")

        # 顶部布局：图标 + 文字（水平排列）
        top_layout = QHBoxLayout()
        top_layout.addWidget(icon_label)
        top_layout.addSpacing(10)  # 图标和文字之间的间距

        # 文字布局：主标题 + 提示信息（垂直排列）
        text_layout = QVBoxLayout()
        text_layout.addWidget(text_label)
        text_layout.addWidget(info_label)
        top_layout.addLayout(text_layout)
        top_layout.addStretch()  # 弹性空间，把内容推到左边

        # 按钮布局
        btn_layout = QHBoxLayout()
        btn_layout.addStretch()  # 把按钮推到右边

        # 保存按钮
        save_btn = QPushButton("保存")
        save_btn.setFixedWidth(80)
        save_btn.clicked.connect(self._on_save)

        # 不保存按钮
        discard_btn = QPushButton("不保存")
        discard_btn.setFixedWidth(80)
        discard_btn.clicked.connect(self._on_discard)

        # 取消按钮
        cancel_btn = QPushButton("取消")
        cancel_btn.setFixedWidth(80)
        cancel_btn.clicked.connect(self._on_cancel)

        # 添加按钮到布局
        btn_layout.addWidget(save_btn)
        btn_layout.addWidget(discard_btn)
        btn_layout.addWidget(cancel_btn)

        # 将顶部布局和按钮布局添加到主布局
        layout.addLayout(top_layout)
        layout.addLayout(btn_layout)

        # 设置对话框固定大小
        self.setFixedSize(350, 160)

    def _on_save(self):
        """
        保存按钮点击处理

        设置结果为 "save" 并关闭对话框。
        """
        self.result = "save"
        self.close()

    def _on_discard(self):
        """
        不保存按钮点击处理

        设置结果为 "discard" 并关闭对话框。
        """
        self.result = "discard"
        self.close()

    def _on_cancel(self):
        """
        取消按钮点击处理

        设置结果为 "cancel" 并关闭对话框。
        """
        self.result = "cancel"
        self.close()
