"""
动作管理器模块
==============

这个模块负责创建和管理所有的 QAction（动作）对象。

什么是 QAction？
- QAction 是 Qt 中的一个抽象概念，代表一个可以被执行的操作
- 它可以同时出现在菜单栏、工具栏、右键菜单中
- 当用户点击任何地方的该动作时，都会触发同一个回调函数
- 这避免了为每个位置创建重复的按钮

模块包含：
- ActionManager: 动作管理器类，统一管理所有动作

动作分类：
- 文件操作：新建、打开、保存、打印、预览
- 编辑操作：剪切、复制、粘贴、撤销、重做
- 插入操作：图片、表格、日期时间、列表
- 格式操作：粗体、斜体、下划线、对齐、缩进
- 工具操作：查找、字数统计
"""

from PySide6.QtGui import QAction, QIcon


# ============================================================================
# 动作管理器类
# ============================================================================


class ActionManager:
    """
    动作管理器

    负责创建、存储和提供所有 QAction 对象。

    属性：
        parent: 父窗口（主窗口）
        actions: 存储所有动作的字典，键为动作名称，值为 QAction 对象

    使用方法：
        # 创建管理器
        am = ActionManager(main_window)

        # 获取动作并添加到工具栏
        toolbar.addAction(am.get("new"))
        toolbar.addAction(am.get("open"))
    """

    def __init__(self, parent):
        """
        初始化动作管理器

        参数：
            parent: 父窗口，动作的父对象
        """
        self.parent = parent
        self.actions = {}  # 动作字典
        self._create_actions()  # 创建所有动作

    def _create_action(
        self,
        name,
        text,
        callback,
        shortcut=None,
        icon=None,
        status_tip=None,
        checkable=False,
    ):
        """
        创建并配置一个动作

        这是一个辅助方法，用于简化动作的创建过程。

        参数：
            name: 动作名称（用于查找，如 "new"）
            text: 显示文本（如 "新建"）
            callback: 回调函数（点击时执行的函数）
            shortcut: 快捷键（可选，如 "Ctrl+N"）
            icon: 图标路径（可选，如 "素材/新文件.png"）
            status_tip: 状态栏提示（可选，鼠标悬停时显示）
            checkable: 是否可选中（可选，用于开关型按钮）

        返回：
            QAction: 创建的动作对象
        """
        # 创建动作，parent 是动作的父对象
        action = QAction(text, self.parent)

        # 连接 triggered 信号到回调函数
        # 当动作被触发（点击按钮、按下快捷键等）时，调用 callback
        action.triggered.connect(callback)

        # 设置快捷键（如果有）
        if shortcut:
            action.setShortcut(shortcut)

        # 设置图标（如果有）
        if icon:
            action.setIcon(QIcon(icon))

        # 设置状态栏提示（如果有）
        if status_tip:
            action.setStatusTip(status_tip)

        # 设置是否可选中（用于开关型按钮）
        if checkable:
            action.setCheckable(True)

        # 存储到字典中
        self.actions[name] = action
        return action

    def _create_actions(self):
        """
        创建所有动作

        这个方法创建编辑器所需的所有动作，并存储到 actions 字典中。
        动作按功能分组创建。
        """
        p = self.parent  # 简化代码，p 指向主窗口

        # ====================================================================
        # 文件操作动作
        # ====================================================================

        # 新建 - 创建新文档（新标签页）
        self._create_action(
            "new", "新建", p.new, "Ctrl+N", "素材/新文件.png", "创建新文档"
        )

        # 打开 - 打开现有文档
        self._create_action(
            "open", "打开", p.open, "Ctrl+O", "素材/文件夹.png", "打开现有文档"
        )

        # 保存 - 保存当前文档
        self._create_action(
            "save", "保存", p.save, "Ctrl+S", "素材/保存.png", "保存文档"
        )

        # 打印 - 打印当前文档
        self._create_action(
            "print", "打印", p.print_document, "Ctrl+P", "素材/打印.png", "打印文档"
        )

        # 预览 - 打印预览
        self._create_action(
            "preview",
            "预览",
            p.preview,
            "Ctrl+Shift+P",
            "素材/预览.png",
            "打印前预览页面",
        )

        # ====================================================================
        # 编辑操作动作
        # ====================================================================
        # 注意：编辑操作使用 lambda 表达式，因为需要获取当前的文本编辑器
        # p.current_text() 返回当前标签页的文本编辑器

        # 剪切 - 剪切选中的文本
        self._create_action(
            "cut",
            "剪切",
            lambda: p.current_text().cut(),  # 调用当前文本编辑器的 cut 方法
            "Ctrl+X",
            "素材/剪切.png",
            "删除并复制文本到剪贴板",
        )

        # 复制 - 复制选中的文本
        self._create_action(
            "copy",
            "复制",
            lambda: p.current_text().copy(),
            "Ctrl+C",
            "素材/复制.png",
            "复制文本到剪贴板",
        )

        # 粘贴 - 粘贴剪贴板内容
        self._create_action(
            "paste",
            "粘贴",
            lambda: p.current_text().paste(),
            "Ctrl+V",
            "素材/粘贴.png",
            "从剪贴板粘贴文本",
        )

        # 撤销 - 撤销上一步操作
        self._create_action(
            "undo",
            "撤销",
            lambda: p.current_text().undo(),
            "Ctrl+Z",
            "素材/撤销.png",
            "撤销上次操作",
        )

        # 重做 - 重做被撤销的操作
        self._create_action(
            "redo",
            "重做",
            lambda: p.current_text().redo(),
            "Ctrl+Y",
            "素材/重做.png",
            "重做上次撤销的操作",
        )

        # ====================================================================
        # 列表动作
        # ====================================================================

        # 项目符号 - 插入无序列表（圆点列表）
        self._create_action(
            "bullet",
            "项目符号",
            p.bullet_list,
            "Ctrl+Shift+B",
            "素材/项目符号.png",
            "插入项目符号列表",
        )

        # 编号列表 - 插入有序列表（数字列表）
        self._create_action(
            "numbered",
            "编号列表",
            p.number_list,
            "Ctrl+Shift+L",
            "素材/编号列表.png",
            "插入编号列表",
        )

        # ====================================================================
        # 工具动作
        # ====================================================================

        # 查找 - 打开查找替换对话框
        self._create_action(
            "find",
            "查找",
            lambda: p.show_dialog("find"),  # 通过 show_dialog 打开对话框
            "Ctrl+F",
            "素材/查找.png",
            "查找并替换文档中的文字",
        )

        # 插入图片 - 在光标位置插入图片
        self._create_action(
            "image",
            "插入图片",
            p.insert_image,
            "Ctrl+Shift+I",
            "素材/插入图片.png",
            "插入图片",
        )

        # 字数统计 - 打开字数统计对话框
        self._create_action(
            "wordcount",
            "字数统计",
            p.word_count,
            "Ctrl+W",
            "素材/字数统计.png",
            "查看字数和字符数统计",
        )

        # 插入日期时间 - 打开日期时间选择对话框
        self._create_action(
            "datetime",
            "插入日期时间",
            lambda: p.show_dialog("datetime"),
            "Ctrl+D",
            "素材/插入日期时间.png",
            "插入当前日期和时间",
        )

        # 插入表格 - 打开表格设置对话框
        self._create_action(
            "table",
            "插入表格",
            lambda: p.show_dialog("table"),
            "Ctrl+T",
            "素材/插入表格.png",
            "插入表格",
        )

        # ====================================================================
        # 格式动作 - 颜色
        # ====================================================================

        # 字体颜色 - 打开颜色选择器设置字体颜色
        self._create_action(
            "fontcolor",
            "字体颜色",
            p.font_color,
            None,  # 没有快捷键
            "素材/字体颜色.png",
            "设置字体颜色",
        )

        # 背景颜色 - 打开颜色选择器设置背景高亮
        self._create_action(
            "backcolor",
            "背景颜色",
            p.highlight,
            None,
            "素材/背景颜色.png",
            "设置背景颜色",
        )

        # ====================================================================
        # 格式动作 - 字体样式
        # ====================================================================

        # 粗体 - 切换粗体
        self._create_action("bold", "粗体", p.bold, None, "素材/粗体.png", "切换粗体")

        # 斜体 - 切换斜体
        self._create_action(
            "italic", "斜体", p.italic, None, "素材/斜体.png", "切换斜体"
        )

        # 下划线 - 切换下划线
        self._create_action(
            "underline", "下划线", p.underline, None, "素材/下划线.png", "切换下划线"
        )

        # 删除线 - 切换删除线
        self._create_action(
            "strike", "删除线", p.strike, None, "素材/删除线.png", "切换删除线"
        )

        # 上标 - 切换上标（如 x²）
        self._create_action(
            "superscript", "上标", p.super_script, None, "素材/上标.png", "切换上标"
        )

        # 下标 - 切换下标（如 H₂O）
        self._create_action(
            "subscript", "下标", p.sub_script, None, "素材/下标.png", "切换下标"
        )

        # ====================================================================
        # 格式动作 - 对齐
        # ====================================================================

        # 左对齐
        self._create_action(
            "alignleft", "左对齐", p.align_left, None, "素材/左对齐.png", "左对齐"
        )

        # 居中对齐
        self._create_action(
            "aligncenter", "居中", p.align_center, None, "素材/居中.png", "居中对齐"
        )

        # 右对齐
        self._create_action(
            "alignright", "右对齐", p.align_right, None, "素材/右对齐.png", "右对齐"
        )

        # 两端对齐
        self._create_action(
            "alignjustify",
            "两端对齐",
            p.align_justify,
            None,
            "素材/两端对齐.png",
            "两端对齐",
        )

        # ====================================================================
        # 格式动作 - 缩进
        # ====================================================================

        # 增加缩进
        self._create_action(
            "indent", "缩进", p.indent, "Ctrl+Tab", "素材/缩进.png", "增加缩进"
        )

        # 减少缩进
        self._create_action(
            "dedent", "取消缩进", p.dedent, "Shift+Tab", "素材/取消缩进.png", "减少缩进"
        )

    def get(self, name):
        """
        获取动作

        通过名称获取对应的 QAction 对象。

        参数：
            name: 动作名称

        返回：
            QAction 对象，如果不存在则返回 None
        """
        return self.actions.get(name)
