from pathlib import Path
root=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port")
path=root/"tools/port_patches.py"
s=path.read_text(encoding="utf-8")
if "WIDESCREEN + REPEAT ACTION MOD v0.8" in s: print("already patched");raise SystemExit()
old='    ("n.java", "private g a_Lg;", "private Object a_Lg;", 1),'
assert s.count(old)==1
new="""    # WIDESCREEN + REPEAT ACTION MOD v0.8, ported from user's original ASM transformers:
    # 16:9: render at Canvas.getWidth() instead of treating anything beyond 352
    # pixels as a rotated/unsupported display.
    ("v.java", "        e_i = 352;\\n        f_i = 416;", "        e_i = this.getWidth();\\n        f_i = this.getHeight();", 1),
    ("v.java", "        boolean v1 = this.getWidth() != 352;", "        boolean v1 = false; // native host controls supported logical widths", 1),
    ("v.java", "        boolean v6 = this.getWidth() != 352;", "        boolean v6 = false; // native host controls supported logical widths", 1),
    ("v.java", "        boolean v3 = p1 != 352;\\n        J_z = v3;", "        boolean v3 = false;\\n        e_i = p1;\\n        f_i = p2;\\n        J_z = v3;", 1),
    # Repeat actions: release queued key regardless of q_b, and clear the
    # one-shot latch on 2, 5, or FIRE. A held left/right still remains held.
    ("v.java",
     "    public final void keyReleased(int p1) {\\n        if (q_b != 0) {\\n            v.q_v(p1);\\n        }\\n    }",
     "    public final void keyReleased(int p1) {\\n"
     "        v.q_v(p1);\\n"
     "        if (p1 == 50 || p1 == 53 || p1 == -5 || p1 == -1) {\\n"
     "            cd = 0;\\n"
     "        }\\n"
     "    }", 1),
"""
# Include -1 for UP physical host? User wants 2/FIRE, but host v0.7 maps A to KeyUp (-1), need it too.
path.with_suffix(".py.before-mods-v08").write_text(s,encoding="utf-8")
path.write_text(s.replace(old,new+old),encoding="utf-8")
print("Added 5 guarded source patches:",path)
