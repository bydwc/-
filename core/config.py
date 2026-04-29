"""
配置常量
========

存放各种配置常量，方便统一管理和修改。
"""

# 字体大小列表 - 用于格式栏的字号下拉框
FONT_SIZES = [
    "6",
    "7",
    "8",
    "9",
    "10",
    "11",
    "12",
    "13",
    "14",
    "15",
    "16",
    "18",
    "20",
    "22",
    "24",
    "26",
    "28",
    "32",
    "36",
    "40",
    "44",
    "48",
    "54",
    "60",
    "66",
    "72",
    "80",
    "88",
    "96",
]

# 窗口边缘可拖拽调整大小的区域宽度（像素）
RESIZE_MARGIN = 8

# 标题栏高度（像素）
TITLE_BAR_HEIGHT = 45

# Tab 键宽度（像素）
TAB_STOP_DISTANCE = 33

# 支持的文件格式
SUPPORTED_FORMATS = {
    "writer": ".writer",
    "markdown": ".md",
    "html": ".html",
    "text": ".txt",
}

# Markdown 扩展
MARKDOWN_EXTENSIONS = ["tables", "fenced_code", "codehilite"]

# 默认窗口大小
DEFAULT_WIDTH = 1030
DEFAULT_HEIGHT = 800

# 设置存储的组织名和应用名
SETTINGS_ORGANIZATION = "MyEditor"
SETTINGS_APPLICATION = "Writer"
