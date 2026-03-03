import os
import shutil
from datetime import datetime

def create_backup(target_path: str) -> str:
    """Creates a timestamped backup of the target file."""
    if not os.path.exists(target_path):
        raise FileNotFoundError(f"Target file {target_path} does not exist.")
    
    base_dir = os.path.dirname(target_path)
    base_name = os.path.basename(target_path)
    name, ext = os.path.splitext(base_name)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"{name}_{timestamp}{ext}.bak"
    backup_path = os.path.join(base_dir, backup_name)
    
    shutil.copy2(target_path, backup_path)
    return backup_path
