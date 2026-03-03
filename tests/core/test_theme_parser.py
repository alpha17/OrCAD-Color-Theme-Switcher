from src.core.theme_parser import apply_theme_custom

def test_apply_theme_custom(tmp_path):
    ini_file = tmp_path / "target.ini"
    ini_file.write_text("[MyColors]\n# Comment\nbg=white\nfg=black\n\n[Other]\nfoo=bar")
    
    theme_data = {"bg": "black", "fg": "white"}
    
    apply_theme_custom(str(ini_file), "MyColors", theme_data)
    
    content = ini_file.read_text()
    assert "[MyColors]\n# Comment\nbg=black\nfg=white\n" in content
    assert "[Other]\nfoo=bar" in content

from src.core.theme_parser import apply_theme_standard

def test_apply_theme_standard(tmp_path):
    ini_file = tmp_path / "target.ini"
    ini_file.write_text("[MyColors]\nbg=white\nfg=black\n")
    
    theme_data = {"bg": "red", "fg": "green"}
    
    apply_theme_standard(str(ini_file), "MyColors", theme_data)
    
    content = ini_file.read_text()
    assert "bg = red" in content or "bg=red" in content
    assert "fg = green" in content or "fg=green" in content
