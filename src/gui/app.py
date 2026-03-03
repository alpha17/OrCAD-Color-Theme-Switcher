import os
import sys
import configparser


def get_base_dir() -> str:
    """Return the project root directory.

    When running as a PyInstaller --onefile bundle, bundled data lives in
    sys._MEIPASS.  When running as a normal Python script the root is two
    levels above src/gui/app.py.
    """
    if getattr(sys, 'frozen', False):
        # PyInstaller extracts files here at runtime
        return sys._MEIPASS  # type: ignore[attr-defined]
    return os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout,
                             QLineEdit, QPushButton, QComboBox,
                             QCheckBox, QTextEdit, QLabel)

# Only these sections contain color data we want to expose in the UI.
# All other sections (ERC Matrix, Log, Page, etc.) are ignored.
ALLOWED_SECTIONS = [
    "Legacy Colors",
    "Dark Colors",
    "Light Colors",
    "Default Colors"
]

class ThemeSwitcherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("EDA Theme Switcher")
        
        layout = QVBoxLayout()
        
        # Target Config
        path_layout = QHBoxLayout()
        self.ini_path_input = QLineEdit()
        self.browse_btn = QPushButton("Browse...")
        path_layout.addWidget(QLabel("INI Path:"))
        path_layout.addWidget(self.ini_path_input)
        path_layout.addWidget(self.browse_btn)
        layout.addLayout(path_layout)
        
        # Mapping
        map_layout = QHBoxLayout()
        self.section_combo = QComboBox()
        self.theme_combo = QComboBox()
        map_layout.addWidget(QLabel("Section:"))
        map_layout.addWidget(self.section_combo)
        map_layout.addWidget(QLabel("Theme:"))
        map_layout.addWidget(self.theme_combo)
        layout.addLayout(map_layout)
        
        # Options
        #self.std_parser_checkbox = QCheckBox("Use standard configparser (Warning: may strip inline comments)")
        #layout.addWidget(self.std_parser_checkbox)
        
        # Execution
        self.apply_btn = QPushButton("Apply Theme")
        layout.addWidget(self.apply_btn)
        
        # Status
        self.status_console = QTextEdit()
        self.status_console.setReadOnly(True)
        layout.addWidget(QLabel("Status Console:"))
        layout.addWidget(self.status_console)
        
        self.setLayout(layout)
        
        # Connect signals
        self.browse_btn.clicked.connect(self.browse_file)
        self.apply_btn.clicked.connect(self.apply_theme)
        
        # Populate initial data
        self.populate_themes()

    def log(self, message):
        self.status_console.append(message)
        
    def populate_themes(self):
        theme_dir = os.path.join(get_base_dir(), 'themes')
        if os.path.exists(theme_dir):
            themes = [f for f in os.listdir(theme_dir) if f.endswith('.ini')]
            self.theme_combo.addItems(themes)
            #self.log(f"Loaded {len(themes)} theme(s) from {theme_dir}")
        else:
            self.log(f"Themes directory not found: {theme_dir}")
            self.apply_btn.setEnabled(False)

    def populate_sections(self, ini_path):
        """Scan the INI file line-by-line for section headers, then filter
        against ALLOWED_SECTIONS.  This avoids configparser mangling EDA
        values that contain special characters."""
        try:
            sections_found = []
            with open(ini_path, 'r', encoding='utf-8', errors='replace') as f:
                for line in f:
                    stripped = line.strip()
                    if stripped.startswith('[') and stripped.endswith(']'):
                        section_name = stripped[1:-1]
                        if section_name in ALLOWED_SECTIONS:
                            sections_found.append(section_name)

            self.section_combo.clear()
            self.section_combo.addItems(sections_found)
            self.log(f"Found {len(sections_found)} color section(s) in '{os.path.basename(ini_path)}'")
            if not sections_found:
                self.log(f"  (No sections matching {ALLOWED_SECTIONS} were found)")
        except Exception as e:
            self.log(f"Error reading sections from {ini_path}: {e}")
        
    def browse_file(self):
        from PyQt6.QtWidgets import QFileDialog
        file_name, _ = QFileDialog.getOpenFileName(self, "Select INI File", "", "INI Files (*.ini);;All Files (*)")
        if file_name:
            self.ini_path_input.setText(file_name)
            self.log(f"Selected file: {file_name}")
            self.populate_sections(file_name)
            
    def get_theme_data(self, theme_filename):
        """Read a theme .ini file and return its key-value pairs.
        Uses line-by-line parsing to preserve case and avoid configparser
        mangling values that contain RGB(...) or special characters."""
        theme_path = os.path.join(get_base_dir(), 'themes', theme_filename)
        theme_data = {}
        try:
            in_section = False
            with open(theme_path, 'r', encoding='utf-8', errors='replace') as f:
                for line in f:
                    stripped = line.strip()
                    if stripped.startswith('[') and stripped.endswith(']'):
                        # The first section we encounter is the theme section.
                        in_section = True
                        continue
                    if in_section and '=' in stripped and not stripped.startswith((';', '#')):
                        key, _, value = stripped.partition('=')
                        theme_data[key.strip()] = value.strip()
        except Exception as e:
            self.log(f"Error reading theme file '{theme_filename}': {e}")
        return theme_data

    def apply_theme(self):
        ini_path = self.ini_path_input.text()
        if not ini_path:
            self.log("Error: Please select an INI file first.")
            return
            
        section = self.section_combo.currentText()
        if not section:
            self.log("Error: Please select a target section.")
            return
            
        theme = self.theme_combo.currentText()
        if not theme:
            self.log("Error: Please select a theme.")
            return
            
        #use_std = self.std_parser_checkbox.isChecked()
        use_std = False
        
        self.log(f"Applying theme '{theme}' to section '{section}' in '{ini_path}'...")
        
        try:
            theme_data = self.get_theme_data(theme)
            if not theme_data:
                self.log(f"Error: Could not read theme data from {theme}")
                return
                
            from src.core.theme_parser import apply_theme_custom, apply_theme_standard
            
            if use_std:
                self.log("Warning: Using standard parser might strip inline comments.")
                apply_theme_standard(ini_path, section, theme_data)
            else:
                apply_theme_custom(ini_path, section, theme_data)
                
            self.log(f"Successfully applied theme '{theme}'!")
        except Exception as e:
            self.log(f"Error applying theme: {e}")

if __name__ == "__main__":
    import sys
    import qdarktheme
    from PyQt6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    app.setStyleSheet(qdarktheme.load_stylesheet())
    window = ThemeSwitcherApp()
    window.show()
    sys.exit(app.exec())
