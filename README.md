# 💼 ProOrganizer - Professional-Grade File Management

A robust, cross-platform Python automation tool that intelligently organizes files into categorized subfolders based on file extensions. Professional-grade file organization made simple - perfect for keeping your Downloads folder, Desktop, and entire laptop tidy with zero effort.

![Python Version](https://img.shields.io/badge/python-3.6+-blue.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## ✨ Features

- 🚀 **Automated Organization**: Instantly categorize files by type
- 🛡️ **Safety First**: Built-in protection for system files and directories
- 🔄 **Duplicate Handling**: Smart renaming to prevent file overwrites
- 🌐 **Cross-Platform**: Works seamlessly on Windows, macOS, and Linux
- 👁️ **Dry-Run Mode**: Preview changes before execution
- 📊 **Visual Reports**: Beautiful summary with file counts and progress bars
- ⚡ **Multi-Directory Support**: Organize single folder or entire laptop

## 📂 File Categories

Files are automatically organized into these categories:

| Category | Extensions |
|----------|-----------|
| 📸 **Images** | `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.webp`, `.svg` |
| 🎬 **Videos** | `.mp4`, `.mkv`, `.avi`, `.mov`, `.wmv` |
| 🎵 **Music** | `.mp3`, `.wav`, `.aac`, `.flac`, `.ogg` |
| 📄 **Documents** | `.pdf`, `.doc`, `.docx`, `.xls`, `.xlsx`, `.ppt`, `.pptx`, `.txt` |
| 🗜️ **Compressed** | `.zip`, `.rar`, `.7z`, `.tar`, `.gz` |
| 💾 **Programs** | `.exe`, `.msi`, `.dmg`, `.apk` |
| 💻 **Code** | `.py`, `.java`, `.js`, `.html`, `.css`, `.cpp`, `.c`, `.sql` |
| 📦 **Others** | Any unrecognized file types |

## 🚀 Quick Start

### Prerequisites

- Python 3.6 or higher
- No external dependencies required (uses only standard library)

### Installation

1. Clone this repository:
```bash
git clone https://github.com/praveen24032003/ProOrganizer---Professional-grade.git
cd ProOrganizer---Professional-grade
```

2. Make the scripts executable (optional):
```bash
chmod +x organize_downloads.py organize_laptop.py
```

### Usage

#### Option 1: Organize Downloads Folder
```bash
# Preview changes first (recommended)
python organize_downloads.py --dry-run

# Execute organization
python organize_downloads.py
```

#### Option 2: Organize Specific Directory
```bash
# Organize a custom directory
python organize_downloads.py --path "C:\Users\YourName\Desktop"

# Dry-run on specific path
python organize_downloads.py --path "/home/user/documents" --dry-run
```

#### Option 3: Organize Entire Laptop
```bash
# Organize all user directories (Desktop, Documents, Downloads, etc.)
python organize_laptop.py --user-dirs

# Preview first
python organize_laptop.py --user-dirs --dry-run

# Organize all drives (advanced - excludes system folders)
python organize_laptop.py --all-drives
```

## 📸 Screenshots

### Before Organization
```
Downloads/
├── vacation.jpg
├── report.pdf
├── song.mp3
├── movie.mp4
├── project.zip
└── setup.exe
```

### After Organization
```
Downloads/
├── Images/
│   └── vacation.jpg
├── Documents/
│   └── report.pdf
├── Music/
│   └── song.mp3
├── Videos/
│   └── movie.mp4
├── Compressed/
│   └── project.zip
└── Programs/
    └── setup.exe
```

### Sample Output
```
============================================================
DOWNLOADS FOLDER ORGANIZER
============================================================
📁 Downloads folder: C:\Users\John\Downloads

============================================================
STEP 1: Creating category folders...
============================================================
✓ Created folder: Images
✓ Created folder: Videos
✓ Created folder: Documents

============================================================
STEP 2: Scanning and organizing files...
============================================================
✓ Moved: vacation.jpg → Images/
✓ Moved: report.pdf → Documents/
✓ Moved: song.mp3 → Music/

============================================================
SUMMARY REPORT
============================================================
Total files moved: 15

Breakdown by category:
----------------------------------------
  Documents       :    5 files  █████
  Images          :    8 files  ████████
  Videos          :    2 files  ██
----------------------------------------
============================================================

✓ Organization complete! Your Downloads folder is now tidy.
```

## 🛡️ Safety Features

### System Protection
The scripts automatically exclude critical directories to prevent system damage:
- Windows folders (`C:\Windows`, `Program Files`, `ProgramData`)
- System directories (`AppData`, `$Recycle.Bin`, `Recovery`)
- Hidden files (starting with `.`)
- Development folders (`node_modules`, `__pycache__`, `.git`)

### Safe Operations
- ✅ Only organizes **files**, never moves folders
- ✅ Skips hidden and system files
- ✅ Handles duplicate filenames gracefully (appends numbers)
- ✅ Provides dry-run mode for risk-free preview
- ✅ Comprehensive error handling

## ⚙️ Configuration

You can customize file categories by editing the `FILE_CATEGORIES` dictionary in the script:

```python
FILE_CATEGORIES = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp', '.svg'],
    'Videos': ['.mp4', '.mkv', '.avi', '.mov', '.wmv'],
    # Add your own categories here
    'MyCategory': ['.ext1', '.ext2'],
}
```

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Ideas for Contribution
- Add more file categories
- Create a GUI interface
- Add scheduling/automation features
- Implement file compression for old files
- Add undo functionality
- Multi-language support

## 📋 Requirements

- Python 3.6+
- Standard library only (no pip install needed!)

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with Python's `pathlib` for cross-platform compatibility
- Uses `shutil` for safe file operations
- Designed with safety and user experience in mind

## 📧 Contact & Support

- **Author**: Senior Python Automation Engineer
- **Issues**: Please report bugs via GitHub Issues
- **Star** ⭐ this repository if you find it useful!

## 🗺️ Roadmap

- [ ] GUI application using Tkinter/PyQt
- [ ] Scheduled automatic organization
- [ ] Cloud storage integration
- [ ] File deduplication
- [ ] Smart categorization using ML
- [ ] Mobile companion app

---

**Made with ❤️ by automation engineers for productivity enthusiasts**

*Keep your digital life organized, one file at a time!*
