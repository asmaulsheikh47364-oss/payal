import subprocess, sys
sys.argv=['x']
exec(open('gen.py').read().split("os.makedirs('f'")[0])
N=120
for i in range(N):
    open('g/a.svg','w').write(frame(i/N,'#0f172a'))
    subprocess.run(['rsvg-convert','-w','2160','-h','2160','g/a.svg','-o',f'g/k{i:03d}.png'],check=True)
    open('g/b.svg','w').write(frame(i/N))
    subprocess.run(['rsvg-convert','-w','1080','-h','1080','g/b.svg','-o',f'g/t{i:03d}.png'],check=True)
open('s.svg','w').write(frame(0))
subprocess.run(['rsvg-convert','-w','4096','-h','4096','s.svg','-o','mera_logo_4k.png'],check=True)
