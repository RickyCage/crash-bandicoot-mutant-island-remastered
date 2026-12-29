"""Crash Mutant Island port-specific Java modifications.

The original decompiled sources in cb/src remain untouched. Only the translated
C++ build gets these adaptations. Exact-match guards reject source drift.
Java interface g's four implementers have incompatible Java superclasses for
the j2cpp single-base model. Using Object as the callback holder with explicit
dispatch preserves the actual targets while avoiding unsafe C++ casts.
"""

CALLBACKS = """    // Native port: the Java callback interface g is dispatched explicitly.
    private static void portCallbackA(Object target, n item) {
        if (target == null) throw new NullPointerException();
        if (target instanceof ag) ((ag)target).a(item);
        else if (target instanceof ak) ((ak)target).a(item);
        else if (target instanceof ao) ((ao)target).a(item);
        else if (target instanceof s) ((s)target).a(item);
    }

    private static void portCallbackB(Object target, n item) {
        if (target == null) throw new NullPointerException();
        if (target instanceof ag) ((ag)target).b(item);
        else if (target instanceof ak) ((ak)target).b(item);
        else if (target instanceof ao) ((ao)target).b(item);
        else if (target instanceof s) ((s)target).b(item);
    }

"""

PORT_PATCHES: list[tuple[str, str, str, int]] = [
    # WIDESCREEN + REPEAT ACTION MOD v0.8, ported from user's original ASM transformers:
    # 16:9: render at Canvas.getWidth() instead of treating anything beyond 352
    # pixels as a rotated/unsupported display.
    ("v.java", "        e_i = 352;\n        f_i = 416;", "        e_i = this.getWidth();\n        f_i = this.getHeight();", 1),
    ("v.java", "        boolean v1 = this.getWidth() != 352;", "        boolean v1 = false; // native host controls supported logical widths", 1),
    ("v.java", "        boolean v6 = this.getWidth() != 352;", "        boolean v6 = false; // native host controls supported logical widths", 1),
    ("v.java", "        boolean v3 = p1 != 352;\n        J_z = v3;", "        boolean v3 = false;\n        e_i = p1;\n        f_i = p2;\n        J_z = v3;", 1),
    # Repeat actions: release queued key regardless of q_b, and clear the
    # one-shot latch on 2, 5, or FIRE. A held left/right still remains held.
    ("v.java",
     "    public final void keyReleased(int p1) {\n        if (q_b != 0) {\n            v.q_v(p1);\n        }\n    }",
     "    public final void keyReleased(int p1) {\n"
     "        v.q_v(p1);\n"
     "        if (p1 == 50 || p1 == 53 || p1 == -5 || p1 == -1) {\n"
     "            cd = 0;\n"
     "        }\n"
     "    }", 1),
    # NATIVE_INTERFACE_I_DISPATCH_V012: see fix_interface_i_v012.py.
    ('s.java', 'public static i a_Li;', 'public static Object a_Li;', 1),
    ('s.java', '    private void a(i p1, int p2, short p3) {', '    // NATIVE_INTERFACE_I_DISPATCH_V012: Java i is an interface of ab/ap/z\n    // with three unrelated concrete supertype paths. Dispatch by actual\n    // object type to preserve Java interface semantics without C++ MI.\n    private static void portICancel(Object target) {\n        if (target == null) throw new NullPointerException();\n        if (target instanceof ap) ((ap) target).c_v();\n        else if (target instanceof ab) ((ab) target).c_v();\n        else if (target instanceof z) ((z) target).c_v();\n        else throw new ClassCastException();\n    }\n    private static boolean portIActive(Object target) {\n        if (target == null) throw new NullPointerException();\n        if (target instanceof ap) return ((ap) target).a_z();\n        if (target instanceof ab) return ((ab) target).a_z();\n        if (target instanceof z) return ((z) target).a_z();\n        throw new ClassCastException();\n    }\n    private static int portIAction(Object target, boolean action) {\n        if (target == null) throw new NullPointerException();\n        if (target instanceof ap) return ((ap) target).a_i(action);\n        if (target instanceof ab) return ((ab) target).a_i(action);\n        if (target instanceof z) return ((z) target).a_i(action);\n        throw new ClassCastException();\n    }\n    private static void portIDraw(Object target, Graphics g, int x, int y) {\n        if (target == null) throw new NullPointerException();\n        if (target instanceof ap) ((ap) target).a_(g, x, y);\n        else if (target instanceof ab) ((ab) target).a_(g, x, y);\n        else if (target instanceof z) ((z) target).a_(g, x, y);\n        else throw new ClassCastException();\n    }\n\n    private void portICapture(Object p1, int p2, short p3) {', 1),
    ('s.java', 'this.a((i) p1, p2, (short)', 'this.portICapture((Object) p1, p2, (short)', 3),
    ('s.java', 'a_Li.c();', 'portICancel(a_Li);', 4),
    ('s.java', 'a_Li.a()', 'portIActive(a_Li)', 6),
    ('s.java', 'a_Li.a(this.i_z())', 'portIAction(a_Li, this.i_z())', 1),
    ('s.java', 'a_Li.a_(p1, v2, v3);', 'portIDraw(a_Li, p1, v2, v3);', 1),
    ("n.java", "private g a_Lg;", "private Object a_Lg;", 1),
    ("n.java", " g p", " Object p", 5),
    ("n.java", "this.a_Lg.a(this);", "portCallbackA(this.a_Lg, this);", 1),
    ("n.java", "this.a_Lg.b(this);", "portCallbackB(this.a_Lg, this);", 1),
    ("n.java", "    public final void g_() {", CALLBACKS + "    public final void g_() {", 1),
]
