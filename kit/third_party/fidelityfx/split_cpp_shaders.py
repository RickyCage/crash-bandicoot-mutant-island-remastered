from pathlib import Path
p=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port\kit\host\fidelityfx_shader_sources.h")
data=p.read_text(encoding="utf-8")
import re
for name,delim in [("kFsrSource","FXFSR"),("kCasSource","FXCAS")]:
 m=re.search(r'static const char '+name+r'\[\] = R"'+delim+r'\((.*?)\)'+delim+r'";',data,re.S)
 if not m:raise RuntimeError("missing shader "+name)
 src=m.group(1)
 chunks=[src[i:i+14000] for i in range(0,len(src),14000)]
 result='static const char '+name+'[] =\n'+''.join('R"'+delim+'('+x+')'+delim+'"\n' for x in chunks)+';'
 data=data[:m.start()]+result+data[m.end():]
p.write_text(data,encoding="utf-8")
print('Split HLSL into <14 KB C++ literal chunks',len(data))
