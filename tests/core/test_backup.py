import os
import shutil
from pathlib import Path
from src.core.backup import create_backup

def test_create_backup(tmp_path):
    ini_file = tmp_path / "config.ini"
    ini_file.write_text("[section]\nkey=value")
    
    backup_path = create_backup(str(ini_file))
    
    assert Path(backup_path).exists()
    assert Path(backup_path).suffix == ".bak"
    assert "config_" in Path(backup_path).name
