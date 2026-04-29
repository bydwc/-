"""
主题配置模块
============

这个模块定义了编辑器的所有主题配色方案。

包含：
- themes: 主题配置字典，定义了8种不同的颜色主题
- ThemeDialog: 主题选择对话框类
- apply_theme_to_widget: 将主题应用到控件的函数

主题颜色说明：
- title_bar_bg: 标题栏背景色
- title_bar_text: 标题栏文字颜色
- window_bg: 窗口背景色
- text_bg: 文本编辑区背景色
- text_color: 文字颜色
- toolbar_bg: 工具栏背景色
- menubar_bg: 菜单栏背景色
- statusbar_bg: 状态栏背景色
- button_hover: 按钮悬停时的颜色
- close_hover: 关闭按钮悬停时的颜色
- accent: 强调色（用于高亮、选中状态等）
"""

from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QComboBox,
    QPushButton,
    QGridLayout,
    QWidget,
)
from PySide6.QtCore import Qt


# ============================================================================
# 主题配置字典
# ============================================================================
# 每个主题包含一组颜色配置，用于设置编辑器各个部分的外观

themes = {
    # 紫罗兰主题 - 默认主题，紫色系配色
    "紫罗兰": {
        "name": "紫罗兰",
        "title_bar_bg": "#d9c6e2",  # 浅紫色标题栏
        "title_bar_text": "#4a3f5c",  # 深紫色文字
        "window_bg": "#d9c6e2",  # 浅紫色窗口背景
        "text_bg": "#ffffff",  # 白色文本区
        "text_color": "#333333",  # 深灰色文字
        "toolbar_bg": "#d9c6e2",  # 浅紫色工具栏
        "menubar_bg": "#d9c6e2",  # 浅紫色菜单栏
        "statusbar_bg": "#d9c6e2",  # 浅紫色状态栏
        "button_hover": "#c4b0d0",  # 悬停时变深
        "close_hover": "#e74c3c",  # 关闭按钮悬停红色
        "accent": "#8e7aa8",  # 紫色强调色
    },
    # 深色模式 - 适合夜间使用
    "深色模式": {
        "name": "深色模式",
        "title_bar_bg": "#2d2d2d",  # 深灰色标题栏
        "title_bar_text": "#ffffff",  # 白色文字
        "window_bg": "#2d2d2d",  # 深灰色窗口背景
        "text_bg": "#1e1e1e",  # 更深的文本区
        "text_color": "#d4d4d4",  # 浅灰色文字
        "toolbar_bg": "#3d3d3d",  # 稍浅的灰色工具栏
        "menubar_bg": "#3d3d3d",
        "statusbar_bg": "#3d3d3d",
        "button_hover": "#4d4d4d",
        "close_hover": "#e74c3c",
        "accent": "#569cd6",  # 蓝色强调色
    },
    # 海洋蓝主题 - 蓝色系配色
    "海洋蓝": {
        "name": "海洋蓝",
        "title_bar_bg": "#1e3a5f",  # 深蓝色标题栏
        "title_bar_text": "#ffffff",
        "window_bg": "#1e5080",  # 海洋蓝背景
        "text_bg": "#ffffff",
        "text_color": "#333333",
        "toolbar_bg": "#1e5080",
        "menubar_bg": "#1e5080",
        "statusbar_bg": "#1e5080",
        "button_hover": "#2a6090",
        "close_hover": "#e74c3c",
        "accent": "#4a90d9",
    },
    # 森林绿主题 - 绿色系配色
    "森林绿": {
        "name": "森林绿",
        "title_bar_bg": "#2d5a3d",  # 深绿色标题栏
        "title_bar_text": "#ffffff",
        "window_bg": "#3a6b4a",  # 森林绿背景
        "text_bg": "#f5f9f5",  # 淡绿色文本区
        "text_color": "#333333",
        "toolbar_bg": "#3a6b4a",
        "menubar_bg": "#3a6b4a",
        "statusbar_bg": "#3a6b4a",
        "button_hover": "#4a7b5a",
        "close_hover": "#e74c3c",
        "accent": "#5a9b6d",
    },
    # 日落橙主题 - 橙色系配色
    "日落橙": {
        "name": "日落橙",
        "title_bar_bg": "#d35400",  # 橙色标题栏
        "title_bar_text": "#ffffff",
        "window_bg": "#dc6a1a",  # 日落橙背景
        "text_bg": "#fff5eb",  # 淡橙色文本区
        "text_color": "#333333",
        "toolbar_bg": "#dc6a1a",
        "menubar_bg": "#dc6a1a",
        "statusbar_bg": "#dc6a1a",
        "button_hover": "#f39c12",  # 金色悬停
        "close_hover": "#c0392b",
        "accent": "#f39c12",
    },
    # 极简白主题 - 简洁白色
    "极简白": {
        "name": "极简白",
        "title_bar_bg": "#f0f0f0",  # 浅灰色标题栏
        "title_bar_text": "#333333",  # 深色文字
        "window_bg": "#ffffff",  # 纯白背景
        "text_bg": "#ffffff",
        "text_color": "#333333",
        "toolbar_bg": "#f0f0f0",
        "menubar_bg": "#f0f0f0",
        "statusbar_bg": "#f0f0f0",
        "button_hover": "#e0e0e0",
        "close_hover": "#e74c3c",
        "accent": "#2196f3",  # 蓝色强调色
    },
    # 樱花粉主题 - 粉色系配色
    "樱花粉": {
        "name": "樱花粉",
        "title_bar_bg": "#ffb7c5",  # 粉色标题栏
        "title_bar_text": "#8b4b5a",  # 深粉色文字
        "window_bg": "#ffcdd6",  # 淡粉色背景
        "text_bg": "#fff5f7",  # 极淡粉色文本区
        "text_color": "#5a4b5a",
        "toolbar_bg": "#ffcdd6",
        "menubar_bg": "#ffcdd6",
        "statusbar_bg": "#ffcdd6",
        "button_hover": "#ffc0cb",
        "close_hover": "#e74c3c",
        "accent": "#ff69b4",  # 亮粉色强调色
    },
    # 科技灰主题 - 现代科技风格
    "科技灰": {
        "name": "科技灰",
        "title_bar_bg": "#4a5568",  # 灰蓝色标题栏
        "title_bar_text": "#ffffff",
        "window_bg": "#5a6578",  # 科技灰背景
        "text_bg": "#f7fafc",  # 极淡灰色文本区
        "text_color": "#2d3748",
        "toolbar_bg": "#5a6578",
        "menubar_bg": "#5a6578",
        "statusbar_bg": "#5a6578",
        "button_hover": "#6a7588",
        "close_hover": "#e74c3c",
        "accent": "#667eea",  # 紫蓝色强调色
    },
}


# ============================================================================
# 主题选择对话框类
# ============================================================================


class ThemeDialog(QDialog):
    """
    主题选择对话框

    允许用户从预定义的主题列表中选择一个主题，
    并实时预览主题效果。

    属性：
        parent: 父窗口（主窗口）
        combo: 主题下拉选择框
        preview_widget: 预览区域
    """

    def __init__(self, parent=None):
        """
        初始化主题对话框

        参数：
            parent: 父窗口，默认为 None
        """
        QDialog.__init__(self, parent)
        self.parent = parent
        self.setWindowTitle("主题设置")
        self.setFixedSize(300, 200)  # 固定对话框大小
        self.initUI()

    def initUI(self):
        """
        初始化用户界面

        创建以下界面元素：
        - 标签：提示用户选择主题
        - 下拉框：列出所有可选主题
        - 预览区：显示主题颜色的预览效果
        - 应用按钮：确认应用选中的主题
        """
        layout = QVBoxLayout(self)

        # 标签：选择主题
        label = QLabel("选择主题:")
        label.setStyleSheet("font-size: 14px; font-weight: bold;")
        layout.addWidget(label)

        # 下拉框：列出所有主题
        self.combo = QComboBox()
        for theme_name in themes.keys():
            self.combo.addItem(theme_name)

        # 设置当前选中的主题为正在使用的主题
        current_theme = (
            self.parent.current_theme
            if hasattr(self.parent, "current_theme")
            else "紫罗兰"
        )
        index = list(themes.keys()).index(current_theme)
        self.combo.setCurrentIndex(index)
        layout.addWidget(self.combo)

        # 预览标签
        preview_label = QLabel("预览:")
        preview_label.setStyleSheet("font-size: 12px; margin-top: 10px;")
        layout.addWidget(preview_label)

        # 预览区域 - 显示主题的标题栏颜色
        self.preview_widget = QWidget()
        self.preview_widget.setFixedHeight(40)
        self.preview_widget.setStyleSheet(
            f"background-color: {themes[current_theme]['title_bar_bg']}; border-radius: 5px;"
        )
        layout.addWidget(self.preview_widget)

        # 当选择改变时更新预览
        self.combo.currentTextChanged.connect(self.update_preview)

        # 应用按钮
        apply_btn = QPushButton("应用")
        apply_btn.clicked.connect(self.apply_theme)
        layout.addWidget(apply_btn)

    def update_preview(self, theme_name):
        """
        更新预览区域

        当用户在下拉框中选择不同主题时调用，
        更新预览区域的颜色以反映新主题。

        参数：
            theme_name: 新选中的主题名称
        """
        theme = themes.get(theme_name, themes["紫罗兰"])
        self.preview_widget.setStyleSheet(
            f"background-color: {theme['title_bar_bg']}; border-radius: 5px;"
        )

    def apply_theme(self):
        """
        应用选中的主题

        当用户点击"应用"按钮时调用，
        将选中的主题应用到主窗口，然后关闭对话框。
        """
        theme_name = self.combo.currentText()
        self.parent.apply_theme(theme_name)
        self.close()


# ============================================================================
# 主题应用函数
# ============================================================================


def apply_theme_to_widget(widget, theme_name):
    """
    将主题应用到指定的控件

    生成完整的 QSS（Qt 样式表）字符串，
    设置控件及其子控件的样式。

    参数：
        widget: 要应用主题的控件
        theme_name: 主题名称

    返回：
        theme: 主题配置字典
    """
    theme = themes.get(theme_name, themes["紫罗兰"])

    # 生成 QSS 样式表
    # QSS 类似于网页的 CSS，用于设置 Qt 控件的样式
    style = f"""
        /* 主窗口和基础控件 */
        QMainWindow, QWidget {{
            background-color: {theme["window_bg"]};
        }}
        
        /* 文本编辑区 */
        QTextEdit {{
            background-color: {theme["text_bg"]};
            color: {theme["text_color"]};
        }}
        
        /* 工具栏 */
        QToolBar {{
            background-color: {theme["toolbar_bg"]};
            spacing: 3px;
        }}
        
        /* 菜单栏 */
        QMenuBar {{
            background-color: {theme["menubar_bg"]};
            color: {theme["title_bar_text"]};
        }}
        
        /* 菜单项选中状态 */
        QMenuBar::item:selected {{
            background-color: {theme["button_hover"]};
        }}
        
        /* 状态栏 */
        QStatusBar {{
            background-color: {theme["statusbar_bg"]};
            color: {theme["title_bar_text"]};
        }}
        
        /* 下拉框 */
        QComboBox {{
            background-color: {theme["window_bg"]};
            color: {theme["title_bar_text"]};
            border: 1px solid {theme["accent"]};
            padding: 2px;
        }}
        
        /* 下拉框悬停状态 */
        QComboBox:hover {{
            border: 1px solid {theme["button_hover"]};
        }}
        
        /* 数字输入框 */
        QSpinBox {{
            background-color: {theme["window_bg"]};
            color: {theme["title_bar_text"]};
            border: 1px solid {theme["accent"]};
            padding: 2px;
        }}
    """

    widget.setStyleSheet(style)
    return theme
