import sys
import sqlite3
from datetime import datetime
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                            QTextEdit, QPushButton, QLineEdit, QListWidget, QComboBox, 
                            QToolBar, QStatusBar, QMenuBar, QMenu, 
                            QDialog, QLabel, QSpinBox, QFormLayout, QMessageBox,
                            QSystemTrayIcon, QStyleFactory, QSplitter, QTabWidget)
from PyQt6.QtGui import QIcon, QFont, QPalette, QColor, QAction, QActionGroup
from PyQt6.QtCore import Qt, QTranslator, QLocale, QLibraryInfo
import os
from pathlib import Path
import json
import uuid
import qdarkstyle

class Note:
    def __init__(self, id, title, content, tags, created_at, updated_at):
        self.id = id
        self.title = title
        self.content = content
        self.tags = tags
        self.created_at = created_at
        self.updated_at = updated_at

class Database:
    def __init__(self, db_name="notes.db"):
        self.conn = sqlite3.connect(db_name)
        self.create_tables()

    def create_tables(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS notes (
                id TEXT PRIMARY KEY,
                title TEXT,
                content TEXT,
                tags TEXT,
                created_at TIMESTAMP,
                updated_at TIMESTAMP
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT
            )
        ''')
        self.conn.commit()

    def save_note(self, note):
        cursor = self.conn.cursor()
        cursor.execute('''
            INSERT OR REPLACE INTO notes (id, title, content, tags, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (note.id, note.title, note.content, note.tags, note.created_at, note.updated_at))
        self.conn.commit()

    def get_all_notes(self):
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM notes ORDER BY updated_at DESC')
        return [Note(*row) for row in cursor.fetchall()]

    def search_notes(self, query, tag=None):
        cursor = self.conn.cursor()
        if tag:
            cursor.execute('''
                SELECT * FROM notes 
                WHERE (title LIKE ? OR content LIKE ?) AND tags LIKE ?
                ORDER BY updated_at DESC
            ''', (f'%{query}%', f'%{query}%', f'%{tag}%'))
        else:
            cursor.execute('''
                SELECT * FROM notes 
                WHERE title LIKE ? OR content LIKE ?
                ORDER BY updated_at DESC
            ''', (f'%{query}%', f'%{query}%'))
        return [Note(*row) for row in cursor.fetchall()]

    def delete_note(self, note_id):
        cursor = self.conn.cursor()
        cursor.execute('DELETE FROM notes WHERE id = ?', (note_id,))
        self.conn.commit()

    def save_setting(self, key, value):
        cursor = self.conn.cursor()
        cursor.execute('INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)', 
                      (key, json.dumps(value)))
        self.conn.commit()

    def load_setting(self, key, default=None):
        cursor = self.conn.cursor()
        cursor.execute('SELECT value FROM settings WHERE key = ?', (key,))
        result = cursor.fetchone()
        return json.loads(result[0]) if result else default

class SettingsDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Settings")
        self.init_ui()

    def init_ui(self):
        layout = QFormLayout()
        
        self.font_size_spin = QSpinBox()
        self.font_size_spin.setRange(8, 24)
        self.font_size_spin.setValue(12)
        
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["Windows 11", "Dark", "Light", "Red", "Blue"])
        
        layout.addRow("Font Size:", self.font_size_spin)
        layout.addRow("Theme:", self.theme_combo)
        
        button_layout = QHBoxLayout()
        save_button = QPushButton("Save")
        cancel_button = QPushButton("Cancel")
        save_button.clicked.connect(self.accept)
        cancel_button.clicked.connect(self.reject)
        
        button_layout.addWidget(save_button)
        button_layout.addWidget(cancel_button)
        
        layout.addRow(button_layout)
        self.setLayout(layout)

class NoteTakingApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.translator = QTranslator()
        self.current_language = "en"
        self.current_note = None
        self.init_ui()
        self.load_settings()
        self.load_notes()

    def init_ui(self):
        self.setWindowTitle("Note Taking App")
        self.setMinimumSize(1000, 600)
        
        # Create central widget and layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        
        # Create splitter
        splitter = QSplitter(Qt.Orientation.Horizontal)
        main_layout.addWidget(splitter)
        
        # Left panel (notes list)
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        
        # Search bar
        self.search_bar = QLineEdit()
        self.search_bar.setPlaceholderText("Search notes...")
        self.search_bar.textChanged.connect(self.search_notes)
        left_layout.addWidget(self.search_bar)
        
        # Tag filter
        self.tag_filter = QComboBox()
        self.tag_filter.addItem("All Tags")
        self.tag_filter.currentTextChanged.connect(self.search_notes)
        left_layout.addWidget(self.tag_filter)
        
        # Notes list
        self.notes_list = QListWidget()
        self.notes_list.itemClicked.connect(self.load_note)
        left_layout.addWidget(self.notes_list)
        
        # Right panel (note editor)
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        
        # Tabs for note editing
        self.tab_widget = QTabWidget()
        self.editor = QTextEdit()
        self.editor.setFont(QFont("Segoe UI", 12))
        self.tab_widget.addTab(self.editor, "Editor")
        
        # Preview tab
        self.preview = QTextEdit()
        self.preview.setReadOnly(True)
        self.tab_widget.addTab(self.preview, "Preview")
        self.editor.textChanged.connect(self.update_preview)
        
        right_layout.addWidget(self.tab_widget)
        
        # Tags input
        self.tags_input = QLineEdit()
        self.tags_input.setPlaceholderText("Enter tags (comma-separated)")
        right_layout.addWidget(self.tags_input)
        
        # Save button
        self.save_button = QPushButton("Save Note")
        self.save_button.clicked.connect(self.save_note)
        right_layout.addWidget(self.save_button)
        
        # Add panels to splitter
        splitter.addWidget(left_panel)
        splitter.addWidget(right_panel)
        splitter.setSizes([300, 700])
        
        # Create toolbar
        self.toolbar = QToolBar()
        self.addToolBar(Qt.ToolBarArea.TopToolBarArea, self.toolbar)
        
        # Toolbar actions
        new_action = QAction(QIcon(), "New Note", self)
        new_action.triggered.connect(self.new_note)
        self.toolbar.addAction(new_action)
        
        delete_action = QAction(QIcon(), "Delete Note", self)
        delete_action.triggered.connect(self.delete_note)
        self.toolbar.addAction(delete_action)
        
        settings_action = QAction(QIcon(), "Settings", self)
        settings_action.triggered.connect(self.show_settings)
        self.toolbar.addAction(settings_action)
        
        # Language selector
        self.language_combo = QComboBox()
        self.language_combo.addItems([
            "English",
            "فارسی",
            "中文",
            "Русский"
        ])
        self.language_combo.currentTextChanged.connect(self.change_language)
        self.toolbar.addWidget(self.language_combo)
        
        # Create menu bar
        menubar = self.create_menubar()
        self.setMenuBar(menubar)
        
        # Status bar
        self.statusbar = QStatusBar()
        self.setStatusBar(self.statusbar)
        
        # System tray
        self.tray_icon = QSystemTrayIcon(self)
        self.tray_icon.setIcon(QIcon())
        tray_menu = QMenu()
        tray_menu.addAction("Show", self.show)
        tray_menu.addAction("Quit", self.close)
        self.tray_icon.setContextMenu(tray_menu)
        self.tray_icon.show()
        
        # Apply initial theme
        self.apply_theme("Windows 11")

    def create_menubar(self):
        menubar = QMenuBar()
        
        # File menu
        file_menu = QMenu("File", self)
        new_action = QAction("New Note", self)
        new_action.triggered.connect(self.new_note)
        file_menu.addAction(new_action)
        
        save_action = QAction("Save Note", self)
        save_action.triggered.connect(self.save_note)
        file_menu.addAction(save_action)
        
        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Edit menu
        edit_menu = QMenu("Edit", self)
        undo_action = QAction("Undo", self)
        undo_action.triggered.connect(self.editor.undo)
        edit_menu.addAction(undo_action)
        
        redo_action = QAction("Redo", self)
        redo_action.triggered.connect(self.editor.redo)
        edit_menu.addAction(redo_action)
        
        # View menu
        view_menu = QMenu("View", self)
        theme_group = QActionGroup(self)
        
        themes = ["Windows 11", "Dark", "Light", "Red", "Blue"]
        for theme in themes:
            action = QAction(theme, self, checkable=True)
            action.triggered.connect(lambda checked, t=theme: self.apply_theme(t))
            theme_group.addAction(action)
            view_menu.addAction(action)
        
        # Help menu
        help_menu = QMenu("Help", self)
        about_action = QAction("About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
        
        menubar.addMenu(file_menu)
        menubar.addMenu(edit_menu)
        menubar.addMenu(view_menu)
        menubar.addMenu(help_menu)
        
        return menubar

    def apply_theme(self, theme):
        palette = QPalette()
        
        if theme == "Windows 11":
            QApplication.setStyle(QStyleFactory.create("WindowsVista"))
            palette.setColor(QPalette.ColorRole.Window, QColor(240, 240, 240))
            palette.setColor(QPalette.ColorRole.Base, QColor(255, 255, 255))
            palette.setColor(QPalette.ColorRole.Text, QColor(0, 0, 0))
            palette.setColor(QPalette.ColorRole.Button, QColor(225, 225, 225))
            palette.setColor(QPalette.ColorRole.ButtonText, QColor(0, 0, 0))
            QApplication.instance().setStyleSheet("")
        
        elif theme == "Dark":
            stylesheet = qdarkstyle.load_stylesheet(qt_api='pyqt6')
            QApplication.instance().setStyleSheet(stylesheet)
            palette.setColor(QPalette.ColorRole.Window, QColor(53, 53, 53))
            palette.setColor(QPalette.ColorRole.Base, QColor(42, 42, 42))
            palette.setColor(QPalette.ColorRole.Text, QColor(255, 255, 255))
            palette.setColor(QPalette.ColorRole.Button, QColor(63, 63, 63))
            palette.setColor(QPalette.ColorRole.ButtonText, QColor(255, 255, 255))
        
        elif theme == "Light":
            palette.setColor(QPalette.ColorRole.Window, QColor(255, 255, 255))
            palette.setColor(QPalette.ColorRole.Base, QColor(245, 245, 245))
            palette.setColor(QPalette.ColorRole.Text, QColor(0, 0, 0))
            palette.setColor(QPalette.ColorRole.Button, QColor(235, 235, 235))
            palette.setColor(QPalette.ColorRole.ButtonText, QColor(0, 0, 0))
            QApplication.instance().setStyleSheet("")
        
        elif theme == "Red":
            palette.setColor(QPalette.ColorRole.Window, QColor(255, 235, 235))
            palette.setColor(QPalette.ColorRole.Base, QColor(255, 245, 245))
            palette.setColor(QPalette.ColorRole.Text, QColor(139, 0, 0))
            palette.setColor(QPalette.ColorRole.Button, QColor(255, 192, 203))
            palette.setColor(QPalette.ColorRole.ButtonText, QColor(139, 0, 0))
            QApplication.instance().setStyleSheet("")
        
        elif theme == "Blue":
            palette.setColor(QPalette.ColorRole.Window, QColor(235, 235, 255))
            palette.setColor(QPalette.ColorRole.Base, QColor(245, 245, 255))
            palette.setColor(QPalette.ColorRole.Text, QColor(0, 0, 139))
            palette.setColor(QPalette.ColorRole.Button, QColor(173, 216, 230))
            palette.setColor(QPalette.ColorRole.ButtonText, QColor(0, 0, 139))
            QApplication.instance().setStyleSheet("")
        
        QApplication.setPalette(palette)
        self.db.save_setting("theme", theme)

    def change_language(self, language):
        lang_map = {
            "English": ("en", Qt.LayoutDirection.LeftToRight),
            "فارسی": ("fa", Qt.LayoutDirection.RightToLeft),
            "中文": ("zh", Qt.LayoutDirection.LeftToRight),
            "Русский": ("ru", Qt.LayoutDirection.LeftToRight)
        }
        
        lang_code, direction = lang_map.get(language, ("en", Qt.LayoutDirection.LeftToRight))
        
        if lang_code != self.current_language:
            self.current_language = lang_code
            self.translator.load(f"qt_{lang_code}", QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath))
            QApplication.instance().installTranslator(self.translator)
            
            # Update layout direction
            QApplication.setLayoutDirection(direction)
            
            # Update UI texts
            self.update_ui_texts()
            
            self.db.save_setting("language", language)

    def update_ui_texts(self):
        lang = self.current_language
        texts = {
            "en": {
                "window_title": "Note Taking App",
                "search_placeholder": "Search notes...",
                "tags_placeholder": "Enter tags (comma-separated)",
                "save_button": "Save Note",
                "new_note": "New Note",
                "delete_note": "Delete Note",
                "settings": "Settings",
                "file_menu": "File",
                "edit_menu": "Edit",
                "view_menu": "View",
                "help_menu": "Help",
                "about": "About"
            },
            "fa": {
                "window_title": "برنامه یادداشت‌برداری",
                "search_placeholder": "جستجوی یادداشت‌ها...",
                "tags_placeholder": "برچسب‌ها را وارد کنید (با کاما جدا کنید)",
                "save_button": "ذخیره یادداشت",
                "new_note": "یادداشت جدید",
                "delete_note": "حذف یادداشت",
                "settings": "تنظیمات",
                "file_menu": "فایل",
                "edit_menu": "ویرایش",
                "view_menu": "نمایش",
                "help_menu": "راهنما",
                "about": "درباره"
            },
            "zh": {
                "window_title": "笔记应用程序",
                "search_placeholder": "搜索笔记...",
                "tags_placeholder": "输入标签（用逗号分隔）",
                "save_button": "保存笔记",
                "new_note": "新建笔记",
                "delete_note": "删除笔记",
                "settings": "设置",
                "file_menu": "文件",
                "edit_menu": "编辑",
                "view_menu": "视图",
                "help_menu": "帮助",
                "about": "关于"
            },
            "ru": {
                "window_title": "Приложение для заметок",
                "search_placeholder": "Поиск заметок...",
                "tags_placeholder": "Введите теги (разделяйте запятыми)",
                "save_button": "Сохранить заметку",
                "new_note": "Новая заметка",
                "delete_note": "Удалить заметку",
                "settings": "Настройки",
                "file_menu": "Файл",
                "edit_menu": "Правка",
                "view_menu": "Вид",
                "help_menu": "Справка",
                "about": "О программе"
            }
        }
        
        current_texts = texts.get(lang, texts["en"])
        self.setWindowTitle(current_texts["window_title"])
        self.search_bar.setPlaceholderText(current_texts["search_placeholder"])
        self.tags_input.setPlaceholderText(current_texts["tags_placeholder"])
        self.save_button.setText(current_texts["save_button"])
        
        # Update menu texts
        for menu in self.menuBar().actions():
            if menu.text() in ["File", "فایل", "文件", "Файл"]:
                menu.setText(current_texts["file_menu"])
            elif menu.text() in ["Edit", "ویرایش", "编辑", "Правка"]:
                menu.setText(current_texts["edit_menu"])
            elif menu.text() in ["View", "نمایش", "视图", "Вид"]:
                menu.setText(current_texts["view_menu"])
            elif menu.text() in ["Help", "راهنما", "帮助", "Справка"]:
                menu.setText(current_texts["help_menu"])

    def load_settings(self):
        theme = self.db.load_setting("theme", "Windows 11")
        self.apply_theme(theme)
        
        language = self.db.load_setting("language", "English")
        self.language_combo.setCurrentText(language)
        self.change_language(language)
        
        font_size = self.db.load_setting("font_size", 12)
        font = QFont("Segoe UI", font_size)
        self.editor.setFont(font)
        self.preview.setFont(font)

    def load_notes(self):
        self.notes_list.clear()
        notes = self.db.get_all_notes()
        tags = set()
        
        for note in notes:
            self.notes_list.addItem(f"{note.title} - {note.updated_at}")
            if note.tags:
                tags.update(note.tags.split(","))
        
        self.tag_filter.clear()
        self.tag_filter.addItem("All Tags")
        self.tag_filter.addItems(sorted(tags))

    def search_notes(self):
        query = self.search_bar.text()
        tag = self.tag_filter.currentText() if self.tag_filter.currentText() != "All Tags" else None
        self.notes_list.clear()
        
        notes = self.db.search_notes(query, tag)
        for note in notes:
            self.notes_list.addItem(f"{note.title} - {note.updated_at}")

    def new_note(self):
        self.current_note = None
        self.editor.clear()
        self.tags_input.clear()
        self.preview.clear()

    def load_note(self, item):
        index = self.notes_list.row(item)
        notes = self.db.get_all_notes()
        if index < len(notes):
            self.current_note = notes[index]
            self.editor.setText(self.current_note.content)
            self.tags_input.setText(self.current_note.tags)
            self.update_preview()

    def save_note(self):
        title = self.editor.toPlainText().split("\n")[0][:50] or "Untitled"
        content = self.editor.toPlainText()
        tags = self.tags_input.text()
        now = datetime.now().isoformat()
        
        if not self.current_note:
            self.current_note = Note(
                id=str(uuid.uuid4()),
                title=title,
                content=content,
                tags=tags,
                created_at=now,
                updated_at=now
            )
        else:
            self.current_note.title = title
            self.current_note.content = content
            self.current_note.tags = tags
            self.current_note.updated_at = now
        
        self.db.save_note(self.current_note)
        self.load_notes()
        self.statusbar.showMessage("Note saved", 3000)

    def delete_note(self):
        if self.current_note:
            reply = QMessageBox.question(self, "Delete Note", 
                                      "Are you sure you want to delete this note?",
                                      QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if reply == QMessageBox.StandardButton.Yes:
                self.db.delete_note(self.current_note.id)
                self.new_note()
                self.load_notes()
                self.statusbar.showMessage("Note deleted", 3000)

    def update_preview(self):
        self.preview.setHtml(self.editor.toHtml())

    def show_settings(self):
        dialog = SettingsDialog(self)
        if dialog.exec():
            font_size = dialog.font_size_spin.value()
            theme = dialog.theme_combo.currentText()
            
            self.db.save_setting("font_size", font_size)
            self.db.save_setting("theme", theme)
            
            font = QFont("Segoe UI", font_size)
            self.editor.setFont(font)
            self.preview.setFont(font)
            self.apply_theme(theme)

    def show_about(self):
        QMessageBox.about(self, "About", 
                         "Note Taking App\nVersion 1.0\nA modern note-taking application with multi-language support.")

    def closeEvent(self, event):
        self.tray_icon.hide()
        super().closeEvent(event)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("WindowsVista")
    window = NoteTakingApp()
    window.show()
    sys.exit(app.exec())