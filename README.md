# 文本编辑器 - 开发文档

一个使用 Python 和 PySide6 开发的现代化文本编辑器。本文档将帮助你理解项目的每一部分。

---

## 目录

1. [项目简介](#项目简介)
2. [环境准备](#环境准备)
3. [如何运行](#如何运行)
4. [项目结构详解](#项目结构详解)
5. [核心概念解释](#核心概念解释)
6. [代码详解](#代码详解)
7. [如何添加新功能](#如何添加新功能)
8. [如何添加新主题](#如何添加新主题)
9. [常见问题解答](#常见问题解答)

---

## 项目简介

这是一个类似记事本的文本编辑器，具有以下特点：

- 可以新建、打开、保存文本文件
- 支持字体格式化（粗体、斜体、下划线等）
- 可以插入图片、表格、日期时间
- 支持 8 种主题切换
- 自定义无边框窗口设计

---

## 环境准备

### 第一步：安装 Python

如果你还没有安装 Python：

1. 访问 https://www.python.org/downloads/
2. 下载 Python 3.8 或更高版本
3. 安装时勾选 "Add Python to PATH"

### 第二步：安装 PySide6

打开命令行（CMD 或 PowerShell），输入：

```bash
pip install PySide6
```

等待安装完成。

### 第三步：验证安装

在命令行输入：

```bash
python -c "import PySide6; print('安装成功')"
```

如果显示 "安装成功"，说明环境已准备好。

---

## 如何运行

### 方法一：命令行运行

```bash
cd D:\python\编辑器
python main.py
```

### 方法二：双击运行

直接双击 `main.py` 文件（需要 Python 已关联 .py 文件）

---

## 项目结构详解

```
编辑器/
│
├── main.py                 # 程序入口，从这里开始运行
│
├── window.py               # 主窗口，包含编辑器的核心逻辑
│
├── ext/                    # ext 是 extension（扩展）的缩写
│   │                       # 这个文件夹存放各种扩展功能模块
│   ├── __init__.py         # Python 包的标识文件
│   │                       # 它告诉 Python 这个文件夹是一个包
│   │
│   ├── titlebar.py         # 自定义标题栏（窗口顶部的那一栏）
│   │
│   ├── actions.py          # 动作管理器
│   │                       # 管理所有菜单按钮和工具栏按钮的动作
│   │
│   ├── theme.py            # 主题配置
│   │                       # 定义各种颜色主题
│   │
│   ├── find.py             # 查找替换对话框
│   │
│   ├── table.py            # 插入表格对话框
│   │
│   ├── datetime_ext.py     # 插入日期时间对话框
│   │
│   └── wordcount.py        # 字数统计对话框
│
├── 素材/                    # 存放图标和图片资源
│   ├── favicon.ico         # 窗口图标
│   ├── 新文件.png          # 新建按钮图标
│   ├── 文件夹.png          # 打开按钮图标
│   ├── 保存.png            # 保存按钮图标
│   └── 警告.png            # 警告对话框图标
│
└── 文档/                    # 相关文档资料
```

---

## 核心概念解释

在开始阅读代码之前，你需要理解以下几个概念：

### 1. 什么是 PySide6？

PySide6 是 Qt 框架的 Python 绑定。Qt 是一个跨平台的 C++ 图形界面框架，PySide6 让我们可以用 Python 来使用它。

简单说：PySide6 帮我们创建窗口、按钮、文本框等图形界面。

### 2. 什么是 QMainWindow？

QMainWindow 是一个主窗口类，它已经帮我们准备好了：

- 菜单栏（Menu Bar）- 顶部的"文件"、"编辑"等菜单
- 工具栏（Tool Bar）- 下面的按钮行
- 状态栏（Status Bar）- 底部显示信息的地方
- 中央部件（Central Widget）- 中间的主要内容区域

### 3. 什么是 QWidget？

QWidget 是所有界面元素的基类。按钮、标签、文本框都是 QWidget 的子类。

可以把 QWidget 理解为一个"容器"，它可以包含其他界面元素。

### 4. 什么是信号和槽（Signals and Slots）？

这是 Qt 的核心机制：

- **信号（Signal）**：当某件事发生时发出的通知。比如按钮被点击，就会发出 `clicked` 信号。
- **槽（Slot）**：响应信号的函数。当信号发出时，连接到它的槽函数就会被调用。

示例：
```python
# 当按钮被点击时，调用 my_function
button.clicked.connect(my_function)
```

### 5. 什么是布局（Layout）？

布局用来管理界面元素的位置和大小。

常用的布局有：
- `QVBoxLayout`：垂直布局，元素从上到下排列
- `QHBoxLayout`：水平布局，元素从左到右排列
- `QGridLayout`：网格布局，元素按行列排列

---

## 代码详解

### main.py - 程序入口

这是整个程序的起点，代码非常简单：

```python
import sys
from PySide6.QtWidgets import QApplication
from window import Main

# 创建应用程序对象
# QApplication 管理整个应用程序的控制流和主要设置
# 每个Qt程序必须有且只有一个QApplication实例
app = QApplication(sys.argv)

# 创建主窗口
window = Main()

# 显示窗口
window.show()

# 进入应用程序的主循环
# exec() 会一直运行，直到窗口被关闭
# sys.exit() 确保程序干净地退出
sys.exit(app.exec())
```

**为什么需要 QApplication？**
- 它处理命令行参数
- 它管理应用程序的生命周期
- 它处理事件循环（鼠标点击、键盘输入等）

### window.py - 主窗口

这是最重要的文件，包含编辑器的核心逻辑。让我们分段解析：

#### 类定义和初始化

```python
class Main(QMainWindow):
    def __init__(self):
        super().__init__()  # 调用父类的初始化方法
        
        # 实例变量 - 每个窗口都有自己的一份
        self.filename = ""           # 当前打开的文件名
        self.changes_saved = True    # 更改是否已保存
        self.current_theme = "紫罗兰" # 当前主题
        
        # 对话框字典 - 存储各种对话框实例
        self._dialogs = {
            "find": None,
            "datetime": None,
            "table": None,
            "wordcount": None,
        }
        
        # 设置界面
        self._setup_ui()
```

#### 设置界面

```python
def _setup_ui(self):
    # 设置无边框窗口
    # FramelessWindowHint 去掉系统默认的标题栏
    # Window 确保它是一个独立窗口
    self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Window)
    
    # 设置窗口图标
    self.setWindowIcon(QIcon("素材/favicon (2).ico"))
    
    # 创建中央部件和布局
    # QMainWindow 需要一个中央部件作为主要内容区域
    central = QWidget()
    self.setCentralWidget(central)
    
    # 创建垂直布局
    # 元素会从上到下排列
    layout = QVBoxLayout(central)
    layout.setContentsMargins(0, 0, 0, 0)  # 设置边距为0
    layout.setSpacing(0)  # 设置元素间距为0
    
    # 添加自定义标题栏
    self.title_bar = titlebar.TitleBar(self)
    layout.addWidget(self.title_bar)
    
    # 添加菜单栏
    self.menubar = QMenuBar()
    layout.addWidget(self.menubar)
    
    # 添加工具栏
    self.toolbar = QToolBar("选项")
    layout.addWidget(self.toolbar)
    
    # 添加格式栏
    self.formatbar = QToolBar("格式")
    layout.addWidget(self.formatbar)
    
    # 添加文本编辑区
    self.text = QTextEdit()
    layout.addWidget(self.text)
    
    # ... 更多设置
```

#### 文件操作示例

```python
def save(self):
    # 如果没有文件名，弹出保存对话框
    if not self.filename:
        path, _ = QFileDialog.getSaveFileName(
            self,                    # 父窗口
            "保存文件",               # 对话框标题
            "",                      # 默认文件名
            "文本文件 (*.txt);;所有文件 (*)"  # 文件过滤器
        )
        if not path:  # 用户取消了
            return
        self.filename = path
    
    # 写入文件
    with open(self.filename, "w", encoding="utf-8") as f:
        f.write(self.text.toPlainText())
    
    # 更新标题栏
    self.title_bar.setTitle(f"编辑器 - {self.filename}")
    self.changes_saved = True
```

### ext/titlebar.py - 标题栏

自定义的标题栏，包含图标、标题文本和三个控制按钮。

```python
class TitleBar(QWidget):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent  # 保存对主窗口的引用
        
        # 设置固定高度
        self.setFixedHeight(45)
        
        # 创建水平布局
        layout = QHBoxLayout(self)
        
        # 创建图标标签
        self.icon_label = QLabel()
        self.icon_label.setPixmap(QIcon("素材/favicon (2).ico").pixmap(24, 24))
        layout.addWidget(self.icon_label)
        
        # 创建标题标签
        self.title_label = QLabel("编辑器")
        layout.addWidget(self.title_label)
        
        # 添加弹性空间，把后面的元素推到右边
        layout.addStretch()
        
        # 创建控制按钮
        self.min_btn = QPushButton("─")
        self.min_btn.clicked.connect(self.parent.showMinimized)
        layout.addWidget(self.min_btn)
        
        # ... 最大化、关闭按钮类似
```

#### 实现窗口拖动

```python
def mousePressEvent(self, event):
    # 当鼠标左键按下时，记录拖动起始位置
    if event.button() == Qt.MouseButton.LeftButton:
        self.drag_pos = event.globalPosition().toPoint() - self.parent.frameGeometry().topLeft()

def mouseMoveEvent(self, event):
    # 当鼠标移动时，如果正在拖动，则移动窗口
    if self.drag_pos:
        # 如果窗口是最大化的，先还原
        if self.parent.isMaximized():
            self.parent.showNormal()
        # 移动窗口
        self.parent.move(event.globalPosition().toPoint() - self.drag_pos)

def mouseReleaseEvent(self, event):
    # 鼠标释放时，停止拖动
    self.drag_pos = None
```

### ext/actions.py - 动作管理器

统一管理所有菜单和工具栏的动作。

```python
class ActionManager:
    def __init__(self, parent):
        self.parent = parent
        self.actions = {}  # 用字典存储所有动作
        self._create_actions()
    
    def _create_action(self, name, text, callback, shortcut=None, icon=None, status_tip=None):
        """
        创建一个动作
        
        参数:
            name: 动作的名称（用于查找）
            text: 显示的文本
            callback: 点击时调用的函数
            shortcut: 快捷键（可选）
            icon: 图标路径（可选）
            status_tip: 状态栏提示（可选）
        """
        action = QAction(text, self.parent)
        action.triggered.connect(callback)
        
        if shortcut:
            action.setShortcut(shortcut)
        if icon:
            action.setIcon(QIcon(icon))
        if status_tip:
            action.setStatusTip(status_tip)
        
        self.actions[name] = action
        return action
    
    def get(self, name):
        """通过名称获取动作"""
        return self.actions.get(name)
```

**使用示例：**

```python
# 创建动作管理器
self.action_manager = actions.ActionManager(self)

# 获取"新建"动作并添加到工具栏
self.toolbar.addAction(self.action_manager.get("new"))
```

### ext/theme.py - 主题系统

定义各种颜色主题。

```python
themes = {
    "紫罗兰": {
        "title_bar_bg": "#d9c6e2",     # 标题栏背景色
        "title_bar_text": "#4a3f5c",   # 标题栏文字颜色
        "window_bg": "#d9c6e2",        # 窗口背景色
        "text_bg": "#ffffff",          # 文本区背景色
        "text_color": "#333333",       # 文本颜色
        "toolbar_bg": "#d9c6e2",       # 工具栏背景色
        "menubar_bg": "#d9c6e2",       # 菜单栏背景色
        "statusbar_bg": "#d9c6e2",     # 状态栏背景色
        "button_hover": "#c4b0d0",     # 按钮悬停颜色
        "close_hover": "#e74c3c",      # 关闭按钮悬停颜色
        "accent": "#8e7aa8",           # 强调色
    },
    "深色模式": {
        "title_bar_bg": "#2d2d2d",
        "title_bar_text": "#ffffff",
        # ... 更多配置
    },
}
```

**应用主题：**

```python
def apply_theme(self, name):
    # 获取主题数据
    data = theme.themes.get(name)
    
    # 更新标题栏样式
    self.title_bar.update_style(data)
    
    # 设置样式表
    # QSS (Qt Style Sheet) 类似于网页的 CSS
    self.setStyleSheet(f"""
        QMainWindow {{
            background-color: {data["window_bg"]};
            border-radius: 10px;
        }}
        QTextEdit {{
            background-color: {data["text_bg"]};
            color: {data["text_color"]};
        }}
    """)
```

---

## 如何添加新功能

让我们以添加"插入当前时间"功能为例，一步步说明：

### 第一步：在 ActionManager 中添加动作

打开 `ext/actions.py`，找到 `_create_actions` 方法，添加：

```python
def _create_actions(self):
    # ... 现有代码 ...
    
    # 添加新动作
    self._create_action(
        "inserttime",           # 动作名称
        "插入时间",              # 显示文本
        self.parent.insert_time, # 回调函数（下一步创建）
        "Ctrl+Shift+T",         # 快捷键
        status_tip="插入当前时间"
    )
```

### 第二步：在主窗口添加功能函数

打开 `window.py`，添加方法：

```python
def insert_time(self):
    from datetime import datetime
    # 获取当前时间
    current_time = datetime.now().strftime("%H:%M:%S")
    # 插入到文本中
    cursor = self.text.textCursor()
    cursor.insertText(current_time)
```

### 第三步：添加到工具栏或菜单

在 `_setup_toolbar` 方法中添加：

```python
def _setup_toolbar(self):
    # ... 现有代码 ...
    self.toolbar.addAction(self.action_manager.get("inserttime"))
```

或者在 `_setup_menubar` 中添加到菜单：

```python
# 创建新菜单
insert_menu = self.menubar.addMenu("插入")
insert_menu.addAction(self.action_manager.get("inserttime"))
```

### 第四步：测试

运行程序，点击新按钮或按快捷键，应该能看到当前时间被插入到文本中。

---

## 如何添加新主题

### 第一步：打开主题文件

打开 `ext/theme.py`。

### 第二步：添加主题配置

在 `themes` 字典中添加：

```python
themes = {
    # ... 现有主题 ...
    
    "我的主题": {
        "name": "我的主题",
        "title_bar_bg": "#1a1a2e",      # 深蓝色背景
        "title_bar_text": "#eaeaea",    # 浅灰文字
        "window_bg": "#16213e",         # 窗口背景
        "text_bg": "#0f3460",           # 文本区背景
        "text_color": "#eaeaea",        # 文本颜色
        "toolbar_bg": "#1a1a2e",
        "menubar_bg": "#1a1a2e",
        "statusbar_bg": "#1a1a2e",
        "button_hover": "#e94560",      # 红色悬停
        "close_hover": "#e94560",
        "accent": "#e94560",
    },
}
```

### 第三步：选择颜色

你可以使用在线颜色选择器：
- https://colorhunt.co/ - 配色方案
- https://coolors.co/ - 渐变配色
- https://htmlcolorcodes.com/ - 颜色代码

### 第四步：测试

运行程序，在"主题"菜单中选择你新添加的主题。

---

## 常见问题解答

### Q1: 为什么我的图标不显示？

检查图标文件路径是否正确。路径是相对于程序运行目录的。

```python
# 正确示例
QIcon("素材/新文件.png")

# 错误示例（路径不对）
QIcon("新文件.png")
```

### Q2: 如何修改窗口标题？

```python
self.title_bar.setTitle("新标题")
```

### Q3: 如何添加新的快捷键？

在创建动作时设置 `shortcut` 参数：

```python
self._create_action("myaction", "我的功能", callback, "Ctrl+M")
```

支持的快捷键格式：
- `Ctrl+S` - Ctrl 加字母
- `Ctrl+Shift+S` - Ctrl 和 Shift 加字母
- `F1` - 功能键
- `Ctrl+Alt+Delete` - 多键组合

### Q4: 如何获取文本框中的内容？

```python
text = self.text.toPlainText()  # 获取纯文本
html = self.text.toHtml()       # 获取HTML格式
```

### Q5: 如何设置文本框中的内容？

```python
self.text.setPlainText("新内容")  # 设置纯文本
self.text.setHtml("<b>粗体</b>")  # 设置HTML格式
```

### Q6: 为什么代码有红色波浪线但能运行？

这些是 LSP（语言服务器）的类型检查警告。PySide6 的某些枚举值（如 `QFont.Bold`）在类型检查时可能报错，但运行时是正常的。可以忽略这些警告。

### Q7: 如何调试代码？

1. 使用 print 语句：

```python
def my_function(self):
    print("函数被调用了")
    print(f"当前文件名: {self.filename}")
```

2. 使用 try-except 捕获错误：

```python
try:
    # 可能出错的代码
    with open(filename, "r") as f:
        content = f.read()
except FileNotFoundError:
    print("文件不存在")
except Exception as e:
    print(f"发生错误: {e}")
```

### Q8: 如何打包成 exe 文件？

使用 PyInstaller：

```bash
# 安装 PyInstaller
pip install pyinstaller

# 打包
pyinstaller --onefile --windowed main.py
```

打包后会在 `dist` 文件夹中找到 `main.exe`。

---

## 学习资源

- [PySide6 官方文档](https://doc.qt.io/qtforpython/)
- [Qt 官方教程](https://doc.qt.io/qt-6/)
- [Python 官方教程](https://docs.python.org/zh-cn/3/tutorial/)

---

## 项目作者

如果你有任何问题，欢迎提问！