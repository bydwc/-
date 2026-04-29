"""
对话框基类模块
==============

这个模块提供了自定义对话框的基类，包含：
- DialogTitleBar: 自定义对话框标题栏（支持拖动）
- BaseDialog: 对话框基类（所有自定义对话框的父类）

为什么要自定义对话框？
- 默认的对话框样式与主题系统不一致
- 需要支持无边框窗口的拖动功能
- 统一所有对话框的外观和行为
"""

from PySide6.QtWidgets import (
    QDialog,
    QWidget,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
)
from PySide6.QtCore import Qt
from . import theme


# ============================================================================
# 自定义对话框标题栏
# ============================================================================


class DialogTitleBar(QWidget):
    """
    自定义对话框标题栏

    这是一个用于对话框的自定义标题栏，包含：
    - 标题文本
    - 关闭按钮
    - 拖动窗口功能

    属性：
        dialog: 所属的对话框
        title_label: 显示标题的标签
        close_btn: 关闭按钮
        drag_pos: 拖动时的鼠标位置偏移量
    """

    def __init__(self, parent, title="对话框"):
        """
        初始化标题栏

        参数：
            parent: 父控件（对话框）
            title: 标题文本，默认为"对话框"
        """
        super().__init__(parent)
        self.dialog = parent  # 保存对话框引用
        self.setFixedHeight(35)  # 固定标题栏高度

        # 创建水平布局
        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 0, 10, 0)  # 左右边距10像素

        # 标题标签
        self.title_label = QLabel(title)
        self.title_label.setStyleSheet("font-size: 13px; font-weight: bold;")
        layout.addWidget(self.title_label)

        # 添加弹性空间，把关闭按钮推到右边
        layout.addStretch()

        # 关闭按钮
        close_btn = QPushButton("×")  # 使用 × 符号作为关闭图标
        close_btn.setFixedWidth(30)
        close_btn.clicked.connect(parent.close)  # 点击关闭对话框
        layout.addWidget(close_btn)
        self.close_btn = close_btn

        # 拖动相关变量
        self.drag_pos = None

    def update_style(self, theme_data):
        """
        更新标题栏样式

        根据主题数据设置标题栏的颜色。

        参数：
            theme_data: 主题配置字典
        """
        bg = theme_data.get("title_bar_bg", "#d9c6e2")
        text_color = theme_data.get("title_bar_text", "#4a3f5c")
        hover = theme_data.get("button_hover", "#c4b0d0")
        close_hover = theme_data.get("close_hover", "#e74c3c")

        # 设置标题栏背景色
        self.setStyleSheet(f"background-color: {bg};")

        # 设置标题标签样式
        self.title_label.setStyleSheet(
            f"font-size: 13px; font-weight: bold; color: {text_color}; background-color: transparent;"
        )

        # 设置按钮样式
        btn_style = f"""
            QPushButton {{ background-color: transparent; border: none; font-size: 14px; color: {text_color}; }}
            QPushButton:hover {{ background-color: {hover}; }}
        """
        # 关闭按钮悬停时显示红色
        self.close_btn.setStyleSheet(
            btn_style
            + f"QPushButton:hover {{ background-color: {close_hover}; color: white; }}"
        )

    def mousePressEvent(self, event):
        """
        鼠标按下事件

        当用户按下鼠标左键时，记录拖动的起始位置。
        这是实现窗口拖动的第一步。

        参数：
            event: 鼠标事件对象
        """
        if event.button() == Qt.MouseButton.LeftButton:
            # 计算鼠标相对于窗口左上角的偏移量
            self.drag_pos = (
                event.globalPosition().toPoint() - self.dialog.frameGeometry().topLeft()
            )

    def mouseMoveEvent(self, event):
        """
        鼠标移动事件

        当用户拖动鼠标时，移动对话框的位置。

        参数：
            event: 鼠标事件对象
        """
        if self.drag_pos:
            # 根据鼠标位置计算新的窗口位置
            self.dialog.move(event.globalPosition().toPoint() - self.drag_pos)

    def mouseReleaseEvent(self, event):
        """
        鼠标释放事件

        当用户释放鼠标时，清除拖动状态。

        参数：
            event: 鼠标事件对象
        """
        self.drag_pos = None


# ============================================================================
# 对话框基类
# ============================================================================


class BaseDialog(QDialog):
    """
    对话框基类

    这是所有自定义对话框的父类，提供：
    - 无边框窗口样式
    - 自定义标题栏
    - 主题支持
    - 拖动功能

    子类只需要实现内容区域即可。

    属性：
        parent: 父窗口
        _title: 对话框标题
        _main_layout: 主布局
        _title_bar: 标题栏
        _content_widget: 内容区域容器
    """

    def __init__(self, parent=None, title="对话框"):
        """
        初始化对话框

        参数：
            parent: 父窗口，默认为 None
            title: 对话框标题，默认为"对话框"
        """
        super().__init__(parent)
        self.parent = parent

        # 设置无边框窗口样式
        # FramelessWindowHint: 移除系统标题栏
        # Dialog: 窗口类型为对话框
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Dialog)

        self._title = title
        self._setup_base_ui()  # 设置基础界面
        self._apply_current_theme()  # 应用当前主题

    def _setup_base_ui(self):
        """
        设置基础界面

        创建对话框的基本结构：
        - 主布局（垂直布局）
        - 标题栏（固定在顶部）
        - 内容区域（供子类填充）
        """
        # 主布局
        self._main_layout = QVBoxLayout(self)
        self._main_layout.setContentsMargins(0, 0, 0, 0)  # 无边距
        self._main_layout.setSpacing(0)  # 无间距

        # 标题栏
        self._title_bar = DialogTitleBar(self, self._title)
        self._main_layout.addWidget(self._title_bar)

        # 内容区域容器
        self._content_widget = QWidget()
        self._main_layout.addWidget(self._content_widget)

    def _apply_current_theme(self):
        """
        应用当前主题

        从父窗口获取当前主题，并应用到对话框。
        """
        if self.parent and hasattr(self.parent, "current_theme"):
            theme_data = theme.themes.get(
                self.parent.current_theme, theme.themes["紫罗兰"]
            )
            self.apply_theme(theme_data)

    def apply_theme(self, theme_data):
        """
        应用主题样式

        设置对话框各个部分的颜色。

        参数：
            theme_data: 主题配置字典
        """
        bg = theme_data.get("window_bg", "#d9c6e2")
        text_color = theme_data.get("title_bar_text", "#4a3f5c")

        # 更新标题栏样式
        self._title_bar.update_style(theme_data)

        # 设置内容区域样式
        self._content_widget.setStyleSheet(
            f"background-color: {bg}; color: {text_color};"
        )

        # 设置对话框背景
        self.setStyleSheet(f"background-color: {bg};")

    def showEvent(self, event):
        """
        显示事件

        当对话框显示时，重新应用主题。
        这确保了主题切换后对话框也会更新。

        参数：
            event: 显示事件对象
        """
        super().showEvent(event)
        self._apply_current_theme()
