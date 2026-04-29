"""
文件操作
========

包含文件的新建、打开、保存、打印等功能。
"""

from PySide6.QtWidgets import QFileDialog, QDialog
from PySide6.QtPrintSupport import QPrintPreviewDialog, QPrintDialog


class FileOps:
    """
    文件操作混入类

    包含文件相关的操作方法。
    """

    def new(self):
        """新建文档"""
        self._add_new_tab()

    def open(self):
        """打开文件"""
        paths, _ = QFileDialog.getOpenFileNames(
            self,
            "打开文件",
            "",
            "Writer文档 (*.writer);;Markdown (*.md);;HTML (*.html);;所有文件 (*)",
        )
        for path in paths:
            self._open_file(path)

    def _open_file(self, path):
        """打开指定文件"""
        for i in range(self.tab_widget.count()):
            tab = self.tab_widget.widget(i)
            if tab.filename == path:
                self.tab_widget.setCurrentIndex(i)
                return
        tab = self._add_new_tab(path)
        self.title_bar.setTitle(f"编辑器 - {path}")

    def save(self):
        """保存当前文档"""
        tab = self.current_tab()
        if tab.save():
            self._update_tab_titles()
            self.title_bar.setTitle(f"编辑器 - {tab.filename}")

    def preview(self):
        """打印预览"""
        dlg = QPrintPreviewDialog()
        dlg.paintRequested.connect(lambda p: self.current_text().print_(p))
        dlg.exec()

    def print_document(self):
        """打印文档"""
        dlg = QPrintDialog()
        if dlg.exec() == QDialog.DialogCode.Accepted:
            self.current_text().document().print_(dlg.printer())
