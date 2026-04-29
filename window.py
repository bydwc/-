"""
主窗口模块 - 文本编辑器的核心
============================

这是整个编辑器的核心文件，使用混入类模式将功能分散到不同模块。

模块结构：
=========
Main 类 - 主窗口，继承多个混入类：
    - FileOps: 文件操作（新建、打开、保存、打印）
    - TextFormat: 文本格式化（粗体、斜体、颜色、缩进）
    - EventHandler: 事件处理（关闭、拖拽、调整大小）

主要功能：
=========
- 多标签页编辑
- 文件的新建、打开、保存
- 文本格式化（粗体、斜体、颜色等）
- 插入图片、表格、日期时间
- 查找替换
- 打印和预览
- 主题切换
- 拖拽打开文件
- Markdown 文件渲染显示
"""

from PySide6.QtWidgets import (
    QMainWindow,
    QFontComboBox,
    QComboBox,
    QMessageBox,
    QWidget,
    QVBoxLayout,
    QMenuBar,
    QToolBar,
    QTabWidget,
    QFileDialog,
)
from PySide6.QtGui import QAction, QIcon, QTextListFormat, QImage
from PySide6.QtCore import Qt, QSettings
from PySide6.QtGui import QGuiApplication

from ext import (
    find,
    wordcount,
    datetime_ext,
    table,
    theme,
    titlebar,
    actions,
    close_dialog,
)

from core import TextEdit, EditorTab, FileOps, TextFormat, EventHandler
from core.config import FONT_SIZES


class Main(FileOps, TextFormat, EventHandler, QMainWindow):
    """
    主窗口类

    使用多重继承和混入类模式，将功能分散到不同模块：
    - FileOps: 文件操作
    - TextFormat: 文本格式化
    - EventHandler: 事件处理

    属性：
    ----------
    current_theme : str
        当前使用的主题名称

    _dialogs : dict
        对话框缓存

    _settings : QSettings
        应用程序设置

    title_bar : TitleBar
        自定义标题栏

    menubar : QMenuBar
        菜单栏

    toolbar : QToolBar
        工具栏

    formatbar : QToolBar
        格式栏

    tab_widget : QTabWidget
        标签页容器

    action_manager : ActionManager
        动作管理器
    """

    def __init__(self):
        """
        构造函数

        初始化主窗口，设置QSettings用于保存配置（主题、窗口几何信息），
        然后设置UI并恢复窗口几何信息。
        """
        super().__init__()

        # 对话框缓存字典，避免重复创建
        self._dialogs = {
            "find": None,
            "datetime": None,
            "table": None,
            "wordcount": None,
        }
        # 创建QSettings，保存路径为Windows注册表或配置文件
        # 组织名：MyEditor，应用名：Writer
        self._settings = QSettings("MyEditor", "Writer")
        # 从设置中读取主题，默认"紫罗兰"
        self.current_theme = self._settings.value("theme", "紫罗兰")

        # 设置UI界面
        self._setup_ui()
        # 恢复窗口几何信息（位置和大小）
        self._restore_geometry()
        # 启用拖拽接受功能
        self.setAcceptDrops(True)

    def _setup_ui(self):
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Window)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        self.title_bar = titlebar.TitleBar(self)
        main_layout.addWidget(self.title_bar)

        self.menubar = QMenuBar()
        main_layout.addWidget(self.menubar)

        self.toolbar = QToolBar("选项")
        self.toolbar.setMovable(True)
        main_layout.addWidget(self.toolbar)

        self.formatbar = QToolBar("格式")
        self.formatbar.setMovable(True)
        main_layout.addWidget(self.formatbar)

        self.tab_widget = QTabWidget()
        self.tab_widget.setTabsClosable(True)
        self.tab_widget.setMovable(True)
        self.tab_widget.tabCloseRequested.connect(self._close_tab)
        self.tab_widget.currentChanged.connect(self._on_tab_changed)
        main_layout.addWidget(self.tab_widget)

        self._add_new_tab()

        self.action_manager = actions.ActionManager(self)

        self._setup_toolbar()
        self._setup_formatbar()
        self._setup_menubar()

        self.apply_theme(self.current_theme)

    def _restore_geometry(self):
        """
        恢复窗口几何信息

        从QSettings中读取保存的几何信息（位置和大小）并应用。
        如果没有保存的几何信息，则将窗口设置为默认大小(1030x800)并居中显示。
        """
        geometry = self._settings.value("geometry")
        if geometry:
            # 使用Qt提供的方法恢复窗口几何信息
            self.restoreGeometry(geometry)
        else:
            # 没有保存的几何信息时的默认行为
            self.resize(1030, 800)
            screen = QGuiApplication.primaryScreen().geometry()
            self.move(
                (screen.width() - self.width()) // 2,
                (screen.height() - self.height()) // 2,
            )

    def _save_geometry(self):
        """
        保存窗口几何信息

        将当前窗口的几何信息（位置、大小、窗口状态等）保存到QSettings中，
        以便下次启动时恢复。
        """
        self._settings.setValue("geometry", self.saveGeometry())

    def current_tab(self):
        return self.tab_widget.currentWidget()

    def current_text(self):
        tab = self.current_tab()
        return tab.text if tab else None

    def _add_new_tab(self, filepath=""):
        tab = EditorTab(self, filepath)
        tab.text.cursorPositionChanged.connect(self._update_cursor_position)

        index = self.tab_widget.addTab(tab, tab.get_title())
        self.tab_widget.setCurrentIndex(index)

        return tab

    def _close_tab(self, index):
        tab = self.tab_widget.widget(index)

        if not tab.changes_saved:
            dlg = close_dialog.CloseConfirmDialog(self)
            dlg.exec()

            if dlg.result == "save":
                tab.save()
            elif dlg.result == "cancel":
                return

        self.tab_widget.removeTab(index)
        tab.deleteLater()

        if self.tab_widget.count() == 0:
            self._add_new_tab()

    def _on_tab_changed(self, index):
        tab = self.tab_widget.widget(index)

        if tab and tab.filename:
            self.title_bar.setTitle(f"编辑器 - {tab.filename}")
        else:
            self.title_bar.setTitle("编辑器")

        self._update_tab_titles()

    def _update_tab_titles(self):
        for i in range(self.tab_widget.count()):
            tab = self.tab_widget.widget(i)
            self.tab_widget.setTabText(i, tab.get_title())

    def _setup_toolbar(self):
        a = self.action_manager.get

        for name in ["new", "open", "save", "print", "preview"]:
            self.toolbar.addAction(a(name))
        self.toolbar.addSeparator()

        for name in ["cut", "copy", "paste", "undo", "redo"]:
            self.toolbar.addAction(a(name))
        self.toolbar.addSeparator()

        self.toolbar.addAction(a("bullet"))
        self.toolbar.addAction(a("numbered"))
        self.toolbar.addSeparator()

        for name in ["find", "image", "wordcount", "datetime", "table"]:
            self.toolbar.addAction(a(name))

    def _setup_formatbar(self):
        font_box = QFontComboBox(self)
        font_box.currentFontChanged.connect(self._set_font_family)
        self.formatbar.addWidget(font_box)

        size_box = QComboBox(self)
        size_box.setEditable(True)
        size_box.setMinimumContentsLength(3)
        size_box.addItems(FONT_SIZES)
        size_box.activated.connect(
            lambda s: self.current_text().setFontPointSize(int(s))
        )
        self.formatbar.addWidget(size_box)

        self.formatbar.addSeparator()

        self.formatbar.addAction(self.action_manager.get("fontcolor"))
        self.formatbar.addAction(self.action_manager.get("backcolor"))

        self.formatbar.addSeparator()

        for name in [
            "bold",
            "italic",
            "underline",
            "strike",
            "superscript",
            "subscript",
        ]:
            self.formatbar.addAction(self.action_manager.get(name))

        self.formatbar.addSeparator()

        for name in ["alignleft", "aligncenter", "alignright", "alignjustify"]:
            self.formatbar.addAction(self.action_manager.get(name))

        self.formatbar.addSeparator()

        self.formatbar.addAction(self.action_manager.get("indent"))
        self.formatbar.addAction(self.action_manager.get("dedent"))

    def _setup_menubar(self):
        a = self.action_manager.get

        file_menu = self.menubar.addMenu("文件")
        for name in ["new", "open", "save", "print", "preview"]:
            file_menu.addAction(a(name))

        edit_menu = self.menubar.addMenu("编辑")
        for name in ["undo", "redo", "cut", "copy", "paste", "find"]:
            edit_menu.addAction(a(name))

        view_menu = self.menubar.addMenu("视图")
        view_menu.addAction(self._create_toggle_action("工具栏", self.toolbar))
        view_menu.addAction(self._create_toggle_action("格式栏", self.formatbar))
        view_menu.addAction(self._create_toggle_action("状态栏", self.statusBar()))

        theme_menu = self.menubar.addMenu("主题")
        for name in theme.themes.keys():
            act = QAction(name, self)
            act.triggered.connect(lambda _, n=name: self.apply_theme(n))
            theme_menu.addAction(act)

    def _create_toggle_action(self, text, widget):
        action = QAction(f"切换{text}", self)
        action.triggered.connect(lambda: widget.setVisible(not widget.isVisible()))
        return action

    def show_dialog(self, name):
        if self._dialogs.get(name):
            self._dialogs[name].show()
        elif name == "find":
            self._dialogs[name] = find.Find(self)
            self._dialogs[name].show()
        elif name == "datetime":
            self._dialogs[name] = datetime_ext.DateTime(self)
            self._dialogs[name].show()
        elif name == "table":
            self._dialogs[name] = table.Table(self)
            self._dialogs[name].show()

    def apply_theme(self, name):
        self.current_theme = name
        self._settings.setValue("theme", name)

        data = theme.themes.get(name, theme.themes["紫罗兰"])
        self.title_bar.update_style(data)

        accent = data.get("accent", "#8e7aa8")
        button_hover = data.get("button_hover", "#c4b0d0")

        self.setStyleSheet(f"""
            QMainWindow {{ 
                background-color: {data["window_bg"]}; 
                border-radius: 10px; 
            }}
            
            QWidget {{ 
                background-color: {data["window_bg"]}; 
            }}
            
            QTextEdit {{ 
                background-color: {data["text_bg"]}; 
                color: {data["text_color"]}; 
                border-radius: 8px; 
            }}
            
            QToolBar {{ 
                background-color: {data["toolbar_bg"]}; 
                spacing: 3px; 
            }}
            
            QMenuBar {{ 
                background-color: {data["menubar_bg"]}; 
                color: {data["title_bar_text"]}; 
            }}
            
            QMenuBar::item:selected {{ 
                background-color: {data["button_hover"]}; 
            }}
            
            QStatusBar {{ 
                background-color: {data["statusbar_bg"]}; 
                color: {data["title_bar_text"]}; 
            }}
            
            QTabWidget::pane {{ 
                border: 1px solid {accent}; 
                background: {data["text_bg"]}; 
            }}
            
            QTabBar::tab {{ 
                background: {data["toolbar_bg"]}; 
                color: {data["text_color"]}; 
                padding: 8px 20px; 
            }}
            
            QTabBar::tab:selected {{ 
                background: {accent}; 
                color: white; 
            }}
            
            QTabBar::tab:hover {{ 
                background: {button_hover}; 
            }}
            
            QScrollBar:vertical {{ 
                background: transparent; 
                width: 10px; 
                margin: 0; 
            }}
            QScrollBar::handle:vertical {{ 
                background: {accent}; 
                min-height: 30px; 
                border-radius: 5px; 
                margin: 2px; 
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
            
            QScrollBar:horizontal {{ 
                background: transparent; 
                height: 10px; 
                margin: 0; 
            }}
            QScrollBar::handle:horizontal {{ 
                background: {accent}; 
                min-width: 30px; 
                border-radius: 5px; 
                margin: 2px; 
            }}
            QScrollBar::handle:horizontal:hover {{ 
                background: {button_hover}; 
            }}
            QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{ 
                width: 0; 
            }}
            QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {{ 
                background: transparent; 
            }}
        """)

    def insert_image(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "插入图片", "", "图片 (*.png *.xpm *.jpg *.bmp *.gif)"
        )

        if path:
            img = QImage(path)

            if img.isNull():
                QMessageBox(
                    QMessageBox.Icon.Critical,
                    "图片加载错误",
                    "无法加载图片文件!",
                    QMessageBox.StandardButton.Ok,
                    self,
                ).show()
            else:
                self.current_text().textCursor().insertImage(img, path)

    def word_count(self):
        dlg = wordcount.WordCount(self)
        dlg.getText()
        dlg.show()

    def bullet_list(self):
        self.current_text().textCursor().insertList(QTextListFormat.ListDisc)

    def number_list(self):
        self.current_text().textCursor().insertList(QTextListFormat.ListDecimal)
