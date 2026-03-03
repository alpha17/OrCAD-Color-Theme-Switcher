import json
from pathlib import Path
from src.core.config_manager import load_settings, save_settings

def test_load_save_settings(tmp_path):
    settings_file = tmp_path / "settings.json"
    
    # Save test
    save_settings(str(settings_file), {"last_ini_path": "C:/test.ini"})
    assert settings_file.exists()
    
    # Load test
    data = load_settings(str(settings_file))
    assert data["last_ini_path"] == "C:/test.ini"

from src.core.config_manager import scan_themes

def test_scan_themes(tmp_path):
    themes_dir = tmp_path / "themes"
    themes_dir.mkdir()
    (themes_dir / "monokai.txt").write_text("color=1")
    (themes_dir / "dracula.txt").write_text("color=2")
    (themes_dir / "ignore.ini").write_text("ignore")
    
    themes = scan_themes(str(themes_dir))
    assert len(themes) == 2
    assert "monokai.txt" in themes
