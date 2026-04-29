"""
文本编辑器 - 程序入口文件
===========================

这是整个程序的起点。它负责：
1. 创建 Qt 应用程序实例
2. 创建并显示主窗口
3. 启动事件循环

运行方式：python main.py
"""

import sys
from PySide6.QtWidgets import QApplication
from window import Main


if __name__ == "__main__":
    # 创建 Qt 应用程序实例
    # QApplication 是所有 Qt 程序的核心，它管理整个应用程序的控制流
    # sys.argv 用于接收命令行参数
    app = QApplication(sys.argv)

    # 创建主窗口实例
    # Main 类在 window.py 中定义，包含编辑器的所有界面和功能
    main = Main()

    # 显示窗口
    # 默认窗口是隐藏的，必须调用 show() 才能显示
    main.show()

    # 进入事件循环
    # app.exec() 启动事件循环，程序开始等待用户的操作（点击、输入等）
    # 这是一个阻塞调用，直到窗口关闭才会返回
    # sys.exit() 确保程序干净地退出，返回退出码给操作系统
    sys.exit(app.exec())
