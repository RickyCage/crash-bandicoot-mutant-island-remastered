from pathlib import Path
import re
s=Path(r'D:\Projetos\Crash Bandicoot portkit\native-port\cb\src\v.java').read_text(encoding='utf-8')
a=s.split('private static short[] F_As = new short[] {',1)[1].split('};',1)[0]
n=[int(x) for x in re.findall(r'-?\d+',a)]
rows=[];row=[]
for x in n:
    if x==-1:rows.append(row);row=[]
    else:row.append(x)
for i,x in enumerate(rows):print(i,x)
print('PAUSE SEGMENT',repr(a[a.find('33, 13')-30:a.find('33, 13')+90]))
