import json
import os

def load_settings(settings_path: str = "settings.json") -> dict:
    if not os.path.exists(settings_path):
        return {}
    with open(settings_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_settings(settings_path: str, data: dict):
    with open(settings_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)

def scan_themes(themes_dir: str = "themes") -> list:
    if not os.path.exists(themes_dir):
        return []
    return [f for f in os.listdir(themes_dir) if f.endswith(".txt")]
