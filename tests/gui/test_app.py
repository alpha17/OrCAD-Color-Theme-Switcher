from src.gui.app import ThemeSwitcherApp

def test_gui_elements_exist(qtbot):
    app = ThemeSwitcherApp()
    qtbot.addWidget(app)
    
    assert hasattr(app, "ini_path_input")
    assert hasattr(app, "browse_btn")
    assert hasattr(app, "section_combo")
    assert hasattr(app, "theme_combo")
    assert hasattr(app, "std_parser_checkbox")
    assert hasattr(app, "apply_btn")
    assert hasattr(app, "status_console")
