from pathlib import Path
import re,ctypes
m=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port\cb\analysis\v011-relocated-symbols.map").read_text(errors="replace").splitlines()
symbols=[]
for line in m:
 a=re.match(r"\s*[0-9A-F]{4}:[0-9a-fA-F]{8}\s+(\S+)\s+(000000014[0-9a-fA-F]{7})\s+(f\s+)?(.+)",line)
 if a:
  symbols.append((int(a.group(2),16)-0x140000000,a.group(1),a.group(4).strip()))
symbols.sort()
dbg=ctypes.windll.dbghelp
dbg.UnDecorateSymbolName.argtypes=[ctypes.c_char_p,ctypes.c_char_p,ctypes.c_ulong,ctypes.c_ulong]
def pretty(sym):
 b=ctypes.create_string_buffer(800)
 try:
  if dbg.UnDecorateSymbolName(sym.encode(),b,800,0):return b.value.decode(errors="replace")
 except Exception: pass
 return sym
base=0x7ff642cb0000
addresses=["00007FF642CE9F7E","00007FF642CE9ED7","00007FF642D85D31","00007FF642D6D3B6","00007FF642D5E0D7","00007FF642D6D6E8","00007FF642D2C63C","00007FF642D57BCE"]
import bisect
starts=[v[0] for v in symbols]
print("SYMS",len(symbols))
for raw in addresses:
 at=int(raw,16)-base
 pos=bisect.bisect_right(starts,at)-1
 print("ADDR",raw,"RVA",hex(at))
 for off in (0,-1,-2):
  if pos+off<0:continue
  x,name,obj=symbols[pos+off]
  print(" ",hex(x),"+",hex(at-x),pretty(name)[:250],obj[:95])
