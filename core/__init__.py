"""
核心模块
========

包含编辑器的核心组件：
- TextEdit: 自定义文本编辑器
- EditorTab: 标签页组件
- FileOps: 文件操作混入类
- TextFormat: 文本格式化混入类
- EventHandler: 事件处理器混入类
"""

from .text_edit import TextEdit
from .editor_tab import EditorTab
from .file_ops import FileOps
from .text_format import TextFormat
from .events import EventHandler

__all__ = ["TextEdit", "EditorTab", "FileOps", "TextFormat", "EventHandler"]
