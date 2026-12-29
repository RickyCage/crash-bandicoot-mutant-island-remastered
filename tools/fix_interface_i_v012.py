"""Fix Java interface i, unsupported multiple-super type in J2CPP's C++ model.
Crash's ap/ab/z all extend ad and implement i. Store Object and dispatch to
the real implementer, as with interface g in the same native port.
The original JAR and decompiled cb/src sources remain unchanged.
"""
from pathlib import Path
root=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port")
patches=root/"tools/port_patches.py"
s=patches.read_text(encoding="utf-8")
if "NATIVE_INTERFACE_I_DISPATCH_V012" in s:
    print("ALREADY INSTALLED");raise SystemExit(0)
helpers="""    // NATIVE_INTERFACE_I_DISPATCH_V012: Java i is an interface of ab/ap/z
    // with three unrelated concrete supertype paths. Dispatch by actual
    // object type to preserve Java interface semantics without C++ MI.
    private static void portICancel(Object target) {
        if (target == null) throw new NullPointerException();
        if (target instanceof ap) ((ap) target).c_v();
        else if (target instanceof ab) ((ab) target).c_v();
        else if (target instanceof z) ((z) target).c_v();
        else throw new ClassCastException();
    }
    private static boolean portIActive(Object target) {
        if (target == null) throw new NullPointerException();
        if (target instanceof ap) return ((ap) target).a_z();
        if (target instanceof ab) return ((ab) target).a_z();
        if (target instanceof z) return ((z) target).a_z();
        throw new ClassCastException();
    }
    private static int portIAction(Object target, boolean action) {
        if (target == null) throw new NullPointerException();
        if (target instanceof ap) return ((ap) target).a_i(action);
        if (target instanceof ab) return ((ab) target).a_i(action);
        if (target instanceof z) return ((z) target).a_i(action);
        throw new ClassCastException();
    }
    private static void portIDraw(Object target, Graphics g, int x, int y) {
        if (target == null) throw new NullPointerException();
        if (target instanceof ap) ((ap) target).a_(g, x, y);
        else if (target instanceof ab) ((ab) target).a_(g, x, y);
        else if (target instanceof z) ((z) target).a_(g, x, y);
        else throw new ClassCastException();
    }

"""
anchor='    ("n.java", "private g a_Lg;", "private Object a_Lg;", 1),'
assert s.count(anchor)==1
entries=[
 ("s.java","public static i a_Li;","public static Object a_Li;",1),
 ("s.java","    private void a(i p1, int p2, short p3) {",helpers+"    private void portICapture(Object p1, int p2, short p3) {",1),
 ("s.java","this.a((i) p1, p2, (short)","this.portICapture((Object) p1, p2, (short)",3),
 ("s.java","a_Li.c();","portICancel(a_Li);",4),
 ("s.java","a_Li.a()","portIActive(a_Li)",6),
 ("s.java","a_Li.a(this.i_z())","portIAction(a_Li, this.i_z())",1),
 ("s.java","a_Li.a_(p1, v2, v3);","portIDraw(a_Li, p1, v2, v3);",1),
]
# Ensure the expected count in actual raw Java decompilation.
source=(root/"cb/src/s.java").read_text(encoding="utf-8")
for name,old,new,count in entries:
    actual=source.count(old)
    if actual!=count:raise RuntimeError(f"expected {count}, found {actual}: {old}")
newtext="    # NATIVE_INTERFACE_I_DISPATCH_V012: see fix_interface_i_v012.py.\n"
for name,old,new,count in entries:
    newtext+=f"    ({name!r}, {old!r}, {new!r}, {count}),\n"
bk=patches.with_suffix(".py.before-interface-i-v012")
if not bk.exists():bk.write_text(s,encoding="utf-8")
patches.write_text(s.replace(anchor,newtext+anchor),encoding="utf-8")
print("Added interface i fallback and "+str(len(entries))+" guarded patches to",patches)
