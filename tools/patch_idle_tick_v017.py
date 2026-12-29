from pathlib import Path
root=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port")
changes=[
 ("kit/host/engine_sched.h","    bool audioMixed = false;\n","    bool audioMixed = false;\n    // Max virtual time without a repaint; per-game override, default retains kit behavior.\n    jlong idleTickMs = kIdleTickMs;\n"),
 ("kit/host/engine_sched.cpp","    } else if (g_clock - g_boundary >= kIdleTickMs) {\n","    } else if (g_clock - g_boundary >= g_config.idleTickMs) {\n"),
 ("cb/port/engine/engine_glue.cpp","    config.audioMixed = kAudioMixed; // port.json oracle.audio\n","    config.audioMixed = kAudioMixed; // port.json oracle.audio\n    // v0.17 experiment: avoid 100ms no-repaint gaps during rapid Wumpa collections.\n    config.idleTickMs = 32;\n")
]
for rel,old,new in changes:
 p=root/rel;s=p.read_text(encoding="utf-8")
 assert s.count(old)==1,(rel,s.count(old))
 b=p.with_name(p.name+".before-idle-v017")
 if not b.exists():b.write_bytes(p.read_bytes())
 p.write_text(s.replace(old,new),encoding="utf-8")
print("Scoped v0.17 idle-timeout experiment applied (100ms -> 32ms, Crash only)")
