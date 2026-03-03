pyinstaller `
--onefile `
--windowed `
--name "OrCAD_Theme_Switcher" `
--add-data "themes;themes" `
--paths "." `
src\gui\app.py