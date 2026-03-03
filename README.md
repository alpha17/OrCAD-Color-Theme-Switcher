# OrCAD Theme Switcher

A Python-based GUI application built to safely and efficiently replace color theme configurations (e.g., Monokai, Dracula) within an OrCAD tool's local `.ini` file. This tool allows users to select a target theme section and overwrite its key-value pairs using predefined templates, all while preserving the integrity of the broader OrCAD configuration and inline comments.

## Features

- **Intuitive GUI**: Built with PyQt6 and styled with a modern dark theme (`pyqtdarktheme`).
- **Dual Parsing Modes**:
  - **Custom Parser (Default)**: A line-by-line parser that updates targeted keys while perfectly preserving all surrounding formatting, spacing, and inline comments.
  - **Standard Parser**: An optional fallback mode using Python's built-in `configparser`.
- **Automated Backups**: Never lose your original settings. The tool automatically generates a timestamped backup (`.bak`) of your `.ini` file before applying any new themes.
- **Dynamic Theme Loading**: Automatically rescans the local `/themes/` directory to populate available replacement themes.
- **State Persistence**: The application remembers the last configured `.ini` path between sessions for faster subsequent updates.

## Prerequisites

- **Python 3.9+**
- **Git** (if cloning the repository)

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository_url>
   cd OrCAD_Color_Theme_Switcher
   ```

2. **(Optional) Create a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

*Note: The primary entry point will launch the PyQt6 layout.*

To run the application GUI:
```bash
python -m src.gui.app
```
*(Ensure you have a main event loop configured to instantiate and show `ThemeSwitcherApp`)*

1. **Select INI Path**: Use the `Browse...` button to locate your target OrCAD `.ini` config file.
2. **Select Mapping**:
   - Choose the target **Section** within the ini file you wish to overwrite.
   - Choose the replacement **Theme** from the dropdown (loaded from the `themes/` directory).
3. **Execute**: Click **Apply Theme**.
4. **Logs**: Check the Status Console at the bottom for success messages and the location of your automatically generated backup file.

## Build Instructions

To build a standalone Windows executable, you can use the provided `build.ps1` script. This script utilizes PyInstaller to package the application and the `themes` directory into a single `.exe` file.

1. Ensure you have installed the dependencies (which includes `pyinstaller`):
   ```bash
   pip install -r requirements.txt
   ```

2. Run the build script using PowerShell:
   ```powershell
   .\build.ps1
   ```

3. The generated executable will be located in the `dist` directory as `OrCAD_Theme_Switcher.exe`. You can run this file directly without needing Python installed.

## Examples

Here are some examples of OrCAD after applying different themes using the OrCAD Color Theme Switcher:

### Monokai Theme
![Monokai Theme](images/Monokai.PNG)

### Everforest Theme
![Everforest Theme](images/Everforest.PNG)

### Dracula Theme
![Dracula Theme](images/Dracula.PNG)

### Gruvbox Theme
![Gruvbox Theme](images/Gruvbox.PNG)

## Testing

This project uses `pytest` and `pytest-qt` for comprehensive unit and integration testing.

To run the entire test suite:
```bash
pytest -v
```

To run a specific test module (e.g., the backup core logic):
```bash
pytest tests/core/test_backup.py -v
```

## Project Structure

```text
OrCAD_Color_Theme_Switcher/
├── src/
│   ├── core/                  # Core business logic
│   │   ├── backup.py          # Backup generation protocol
│   │   ├── config_manager.py  # JSON settings and theme scanner
│   │   └── theme_parser.py    # Dual-mode INI parsing logic
│   └── gui/                   # User Interface
│       └── app.py             # PyQt6 Application layout
├── tests/                     # Test suite
│   ├── core/                  # Tests for core modules
│   ├── gui/                   # Tests for GUI components
│   └── test_env.py            # Environment validation
├── themes/                    # (Create this) Directory for .txt theme files
├── requirements.txt           # Python package dependencies
├── pytest.ini                 # Pytest configuration
└── README.md                  # This document
```
