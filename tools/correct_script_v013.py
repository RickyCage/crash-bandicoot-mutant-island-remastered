from pathlib import Path
p=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port\tools\integrated_menu_v013.py")
s=p.read_text(encoding="utf-8")
old="patch(host,'int displayRefresh() {',menu_functions+'int displayRefresh() {')"
new="patch(host,'int displayRefresh() {\\n    DEVMODEW',menu_functions+'int displayRefresh() {\\n    DEVMODEW')"
assert s.count(old)==1
p.write_text(s.replace(old,new),encoding="utf-8")
print("anchor fixed")
