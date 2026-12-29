from pathlib import Path
d=Path(r'D:\Projetos\Crash Bandicoot portkit\native-port\cb\extracted\Txts_Pack_nb_0').read_bytes()
i=16
for n in range(115):
    sz=int.from_bytes(d[i:i+2], 'big')
    s=d[i+2:i+2+sz].decode('utf-8','replace')
    if n<90: print(n,ascii(s[:95]))
    i+=2+sz
    if i>=len(d):break
