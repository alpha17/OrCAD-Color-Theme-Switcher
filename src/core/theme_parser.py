import os

def apply_theme_custom(ini_path: str, target_section: str, theme_data: dict):
    """Apply theme key-value pairs to a target section in an INI file.

    Uses line-by-line editing to preserve comments, whitespace, and the
    original line endings of the file (important for Windows CRLF files).
    """
    # Open with newline='' so Python does NOT translate \r\n → \n.
    # This means each line still carries its original ending ('\r\n' or '\n').
    with open(ini_path, 'r', encoding='utf-8', newline='') as f:
        lines = f.readlines()

    in_target_section = False
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith('[') and stripped.endswith(']'):
            current_section = stripped[1:-1]
            in_target_section = (current_section == target_section)
            continue

        if in_target_section and '=' in stripped and not stripped.startswith((';', '#')):
            # Use partition so that '=' in the *value* (unlikely but safe) is not split.
            key, sep, _val = line.partition('=')
            key_stripped = key.strip()
            if key_stripped in theme_data:
                # Detect the original line ending and preserve it.
                if line.endswith('\r\n'):
                    eol = '\r\n'
                elif line.endswith('\n'):
                    eol = '\n'
                else:
                    eol = ''
                lines[i] = f"{key_stripped}={theme_data[key_stripped]}{eol}"

    # Write back with newline='' so we don't re-translate the endings.
    with open(ini_path, 'w', encoding='utf-8', newline='') as f:
        f.writelines(lines)

import configparser

def apply_theme_standard(ini_path: str, target_section: str, theme_data: dict):
    config = configparser.ConfigParser(strict=False)
    config.optionxform = str  # Preserve case
    config.read(ini_path, encoding='utf-8')
    
    if not config.has_section(target_section):
        config.add_section(target_section)
        
    for k, v in theme_data.items():
        config.set(target_section, k, v)
        
    with open(ini_path, 'w', encoding='utf-8') as f:
        config.write(f)
