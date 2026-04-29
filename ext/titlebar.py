"""
自定义标题栏模块
================

这个模块实现了自定义的窗口标题栏，用于无边框窗口。

为什么需要自定义标题栏？
- 系统默认的标题栏样式单一，无法与主题系统配合
- 无边框窗口（FramelessWindowHint）会移除系统标题栏
- 需要自己实现最小化、最大化、关闭按钮
- 需要自己实现拖动窗口、双击最大化等功能

模块包含：
- TitleBar: 自定义标题栏类

功能：
- 显示窗口图标和标题
- 最小化、最大化/还原、关闭按钮
- 拖动窗口移动
- 双击标题栏最大化/还原
"""

from PySide6.QtWidgets import QWidget, QHBoxLayout, QLabel, QPushButton
from PySide6.QtGui import QIcon
from PySide6.QtCore import Qt, QSize
from . import theme


# ============================================================================
# 自定义标题栏类
# ============================================================================


class TitleBar(QWidget):
    """
    自定义标题栏

    这是一个用于主窗口的自定义标题栏，包含：
    - 窗口图标
    - 窗口标题
    - 最小化按钮
    - 最大化/还原按钮
    - 关闭按钮

    支持的功能：
    - 拖动移动窗口
    - 双击最大化/还原
    - 主题切换

    属性：
        parent: 父窗口（主窗口）
        icon_label: 图标标签
        title_label: 标题标签
        min_btn: 最小化按钮
        max_btn: 最大化/还原按钮
        close_btn: 关闭按钮
        drag_pos: 拖动时的鼠标位置偏移量
    """

    def __init__(self, parent):
        """
        初始化标题栏

        参数：
            parent: 父窗口（主窗口）
        """
        super().__init__(parent)
        self.parent = parent
        self.setFixedHeight(45)  # 固定标题栏高度为 45 像素
        self._setup_ui()  # 设置界面
        self.update_style(theme.themes.get("紫罗兰", {}))  # 应用默认主题样式

    def _setup_ui(self):
        """
        设置用户界面

        创建标题栏的所有界面元素：
        - 图标：显示在左侧
        - 标题：显示在图标右边
        - 控制按钮：显示在右侧（最小化、最大化、关闭）
        """
        # 水平布局
        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 0, 10, 0)  # 左右边距 10 像素

        # 窗口图标
        self.icon_label = QLabel()
        self.icon_label.setPixmap(QIcon("素材/favicon (2).ico").pixmap(QSize(24, 24)))
        layout.addWidget(self.icon_label)

        # 窗口标题
        self.title_label = QLabel("编辑器")
        self.title_label.setStyleSheet("font-size: 14px; font-weight: bold;")
        layout.addWidget(self.title_label)

        # 弹性空间 - 把后面的按钮推到右边
        layout.addStretch()

        # 最小化按钮
        self.min_btn = self._create_button("─", self.parent.showMinimized)
        layout.addWidget(self.min_btn)

        # 最大化/还原按钮
        # 使用 □ 表示可以最大化，❐ 表示可以还原
        self.max_btn = self._create_button("□", self._toggle_maximize)
        layout.addWidget(self.max_btn)

        # 关闭按钮
        self.close_btn = self._create_button("×", self.parent.close)
        layout.addWidget(self.close_btn)

        # 拖动相关变量
        self.drag_pos = None

    def _create_button(self, text, callback):
        """
        创建标题栏按钮

        参数：
            text: 按钮显示的文本
            callback: 点击时调用的函数

        返回：
            QPushButton: 创建的按钮
        """
        btn = QPushButton(text)
        btn.clicked.connect(callback)
        return btn

    def update_style(self, theme_data):
        """
        更新标题栏样式

        根据主题数据设置标题栏的颜色和样式。

        参数：
            theme_data: 主题配置字典
        """
        # 获取主题颜色
        bg = theme_data.get("title_bar_bg", "#d9c6e2")
        text_color = theme_data.get("title_bar_text", "#4a3f5c")
        hover = theme_data.get("button_hover", "#c4b0d0")
        close_hover = theme_data.get("close_hover", "#e74c3c")

        # 设置标题栏背景色
        self.setStyleSheet(f"background-color: {bg};")

        # 设置标题标签样式
        self.title_label.setStyleSheet(
            f"font-size: 14px; font-weight: bold; color: {text_color}; background-color: transparent;"
        )

        # 设置图标背景透明
        self.icon_label.setStyleSheet("background-color: transparent;")

        # 设置按钮样式
        btn_style = f"""
            QPushButton {{
                background-color: transparent;
                border: none;
                font-size: 16px;
                color: {text_color};
                padding: 5px 10px;
            }}
            QPushButton:hover {{
                background-color: {hover};
            }}
        """
        self.min_btn.setStyleSheet(btn_style)
        self.max_btn.setStyleSheet(btn_style)

        # 关闭按钮悬停时显示红色背景
        self.close_btn.setStyleSheet(
            btn_style
            + f"QPushButton:hover {{ background-color: {close_hover}; color: white; }}"
        )

    def _toggle_maximize(self):
        """
        切换最大化/还原状态

        如果窗口已最大化，则还原；否则最大化。
        同时更新按钮图标。
        """
        if self.parent.isMaximized():
            # 已最大化，还原窗口
            self.parent.showNormal()
            self.max_btn.setText("□")  # 显示最大化图标
        else:
            # 未最大化，最大化窗口
            self.parent.showMaximized()
            self.max_btn.setText("❐")  # 显示还原图标

    def mousePressEvent(self, event):
        """
        鼠标按下事件

        当用户在标题栏按下鼠标左键时，记录拖动的起始位置。
        这是实现窗口拖动的第一步。

        参数：
            event: 鼠标事件对象
        """
        if event.button() == Qt.MouseButton.LeftButton:
            # 计算鼠标相对于窗口左上角的偏移量
            # globalPosition() 返回鼠标在屏幕上的绝对位置
            # frameGeometry().topLeft() 返回窗口左上角的位置
            self.drag_pos = (
                event.globalPosition().toPoint() - self.parent.frameGeometry().topLeft()
            )

    def mouseMoveEvent(self, event):
        """
        鼠标移动事件

        当用户拖动鼠标时，移动窗口位置。
        如果窗口当前是最大化状态，会先还原窗口。

        参数：
            event: 鼠标事件对象
        """
        if self.drag_pos:
            # 如果窗口是最大化状态，先还原
            if self.parent.isMaximized():
                self.parent.showNormal()
                self.max_btn.setText("□")

            # 移动窗口到新位置
            # 新位置 = 鼠标当前位置 - 偏移量
            self.parent.move(event.globalPosition().toPoint() - self.drag_pos)

    def mouseReleaseEvent(self, event):
        """
        鼠标释放事件

        当用户释放鼠标时，清除拖动状态。

        参数：
            event: 鼠标事件对象
        """
        self.drag_pos = None

    def mouseDoubleClickEvent(self, event):
        """
        鼠标双击事件

        当用户双击标题栏时，切换最大化/还原状态。
        这是 Windows 窗口的标准行为。

        参数：
            event: 鼠标事件对象
        """
        self._toggle_maximize()

    def setTitle(self, title):
        """
        设置标题文本

        参数：
            title: 新的标题文本
        """
        self.title_label.setText(title)
