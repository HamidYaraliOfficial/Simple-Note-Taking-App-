# Note Taking App

## English

### Overview
The Note Taking App is a modern, feature-rich desktop application designed for efficient note management. Built with Python and PyQt6, it offers a sleek, Windows 11-inspired interface with support for multiple themes and languages, making it ideal for students, professionals, and anyone needing a robust note-taking solution.

### Features
- **Create and Edit Notes**: Write and modify notes with a rich text editor.
- **Tagging System**: Organize notes with comma-separated tags for easy categorization.
- **Advanced Search**: Quickly find notes by title, content, or tags.
- **Multi-language Support**: Interface available in English, Persian, Chinese, and Russian with proper RTL/LTR layout handling.
- **Theming Options**: Choose from Windows 11, Dark, Light, Red, and Blue themes.
- **Preview Mode**: View formatted notes in a dedicated preview tab.
- **System Tray Integration**: Minimize to system tray for quick access.
- **Persistent Storage**: Notes and settings are saved using SQLite.

### Requirements
- Python 3.9 or higher
- PyQt6
- qdarkstyle
- SQLite (included with Python)

### Installation
1. Install Python 3.9+ from [python.org](https://www.python.org).
2. Install required packages:
   ```bash
   pip install PyQt6 qdarkstyle
   ```
3. Run the application:
   ```bash
   python note_taking_app.py
   ```

### Usage
- **Create a Note**: Click "New Note" in the toolbar or menu to start a new note.
- **Save Notes**: Use the "Save Note" button to store your note with tags.
- **Search Notes**: Enter keywords in the search bar or select a tag from the dropdown.
- **Change Language**: Select your preferred language from the toolbar dropdown.
- **Customize Theme**: Go to Settings to adjust font size and theme.
- **Preview Notes**: Switch to the Preview tab to see formatted content.

### Project Structure
- `note_taking_app.py`: Main application code.
- `notes.db`: SQLite database for storing notes and settings.

### Contributing
Contributions are welcome! Please fork the repository, create a new branch, and submit a pull request with your changes. Ensure your code follows PEP 8 guidelines and includes appropriate tests.

### License
This project is licensed under the MIT License.

---

## فارسی

### بررسی اجمالی
برنامه یادداشت‌برداری یک اپلیکیشن دسکتاپ مدرن و پرامکانات است که برای مدیریت کارآمد یادداشت‌ها طراحی شده است. این برنامه با استفاده از پایتون و PyQt6 ساخته شده و دارای رابط کاربری شیک با الهام از ویندوز ۱۱ است که از چندین تم و زبان پشتیبانی می‌کند و برای دانشجویان، حرفه‌ای‌ها و هر کسی که به راه‌حل قوی برای یادداشت‌برداری نیاز دارد، ایده‌آل است.

### ویژگی‌ها
- **ایجاد و ویرایش یادداشت‌ها**: نوشتن و ویرایش یادداشت‌ها با ویرایشگر متن غنی.
- **سیستم برچسب‌گذاری**: سازماندهی یادداشت‌ها با برچسب‌های جدا شده با کاما برای دسته‌بندی آسان.
- **جستجوی پیشرفته**: یافتن سریع یادداشت‌ها بر اساس عنوان، محتوا یا برچسب‌ها.
- **پشتیبانی از چند زبان**: رابط کاربری به زبان‌های انگلیسی، فارسی، چینی و روسی با پشتیبانی از چیدمان راست‌به‌چپ و چپ‌به‌راست.
- **گزینه‌های تم**: انتخاب از میان تم‌های ویندوز ۱۱، تیره، روشن، قرمز و آبی.
- **حالت پیش‌نمایش**: مشاهده یادداشت‌های فرمت‌شده در تب اختصاصی پیش‌نمایش.
- **ادغام با سینی سیستم**: کوچک کردن برنامه به سینی سیستم برای دسترسی سریع.
- **ذخیره‌سازی دائمی**: ذخیره یادداشت‌ها و تنظیمات با استفاده از SQLite.

### پیش‌نیازها
- پایتون ۳.۹ یا بالاتر
- PyQt6
- qdarkstyle
- SQLite (همراه با پایتون ارائه می‌شود)

### نصب
۱. پایتون ۳.۹ یا بالاتر را از [python.org](https://www.python.org) نصب کنید.
۲. بسته‌های مورد نیاز را نصب کنید:
   ```bash
   pip install PyQt6 qdarkstyle
   ```
۳. برنامه را اجرا کنید:
   ```bash
   python note_taking_app.py
   ```

### استفاده
- **ایجاد یادداشت**: روی «یادداشت جدید» در نوار ابزار یا منو کلیک کنید تا یادداشت جدیدی شروع کنید.
- **ذخیره یادداشت‌ها**: از دکمه «ذخیره یادداشت» برای ذخیره یادداشت همراه با برچسب‌ها استفاده کنید.
- **جستجوی یادداشت‌ها**: کلمات کلیدی را در نوار جستجو وارد کنید یا برچسبی را از منوی کشویی انتخاب کنید.
- **تغییر زبان**: زبان مورد نظر خود را از منوی کشویی نوار ابزار انتخاب کنید.
- **شخصی‌سازی تم**: به تنظیمات بروید تا اندازه فونت و تم را تنظیم کنید.
- **پیش‌نمایش یادداشت‌ها**: به تب پیش‌نمایش بروید تا محتوای فرمت‌شده را مشاهده کنید.

### ساختار پروژه
- `note_taking_app.py`: کد اصلی برنامه.
- `notes.db`: پایگاه داده SQLite برای ذخیره یادداشت‌ها و تنظیمات.

### مشارکت
مشارکت‌ها مورد استقبال قرار می‌گیرند! لطفاً مخزن را فورک کنید، شاخه جدیدی ایجاد کنید و درخواست کشیدن خود را با تغییرات ارسال کنید. اطمینان حاصل کنید که کد شما از دستورالعمل‌های PEP 8 پیروی می‌کند و شامل تست‌های مناسب است.

### مجوز
این پروژه تحت مجوز MIT منتشر شده است.

---

## 中文

### 概述
笔记应用程序是一款现代、功能丰富的桌面应用程序，专为高效的笔记管理而设计。它使用 Python 和 PyQt6 构建，拥有灵感来源于 Windows 11 的优雅界面，支持多种主题和语言，非常适合学生、专业人士以及任何需要强大笔记解决方案的用户。

### 功能
- **创建和编辑笔记**：使用富文本编辑器编写和修改笔记。
- **标签系统**：通过逗号分隔的标签组织笔记，便于分类。
- **高级搜索**：通过标题、内容或标签快速查找笔记。
- **多语言支持**：界面支持英语、波斯语、中文和俄语，并正确处理从右到左和从左到右的布局。
- **主题选项**：可选择 Windows 11、暗色、亮色、红色和蓝色主题。
- **预览模式**：在专用预览选项卡中查看格式化的笔记。
- **系统托盘集成**：最小化到系统托盘以便快速访问。
- **持久存储**：使用 SQLite 保存笔记和设置。

### 要求
- Python 3.9 或更高版本
- PyQt6
- qdarkstyle
- SQLite（Python 自带）

### 安装
1. 从 [python.org](https://www.python.org) 安装 Python 3.9 或更高版本。
2. 安装所需包：
   ```bash
   pip install PyQt6 qdarkstyle
   ```
3. 运行应用程序：
   ```bash
   python note_taking_app.py
   ```

### 使用
- **创建笔记**：点击工具栏或菜单中的“新建笔记”开始新笔记。
- **保存笔记**：使用“保存笔记”按钮存储笔记和标签。
- **搜索笔记**：在搜索栏中输入关键字或从下拉菜单中选择标签。
- **更改语言**：从工具栏下拉菜单中选择首选语言。
- **自定义主题**：前往设置调整字体大小和主题。
- **预览笔记**：切换到预览选项卡查看格式化内容。

### 项目结构
- `note_taking_app.py`：主应用程序代码。
- `notes.db`：用于存储笔记和设置的 SQLite 数据库。

### 贡献
欢迎贡献！请 fork 仓库，创建新分支，并提交包含更改的拉取请求。确保您的代码遵循 PEP 8 指南并包含适当的测试。

### 许可证
本项目采用 MIT 许可证。