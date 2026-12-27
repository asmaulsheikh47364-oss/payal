import math, subprocess, os
def lerp(a,b,t): return tuple(int(a[i]*(1-t)+b[i]*t) for i in range(3))
G=(251,191,36); O=(249,115,22); R=(190,18,60)
def col(u):
    u=max(0,min(1,u)); return lerp(G,O,u*2) if u<0.5 else lerp(O,R,(u-0.5)*2)
def frame(t,bg=None,n=9):
    body=''
    if bg: body+=f'<rect width="1024" height="1024" fill="{bg}"/>'
    for k in range(-1,n+1):
        kk=k+t
        s=800*(0.80**kk); rot=11*kk
        u=kk/n
        # fade in at outer end and out at inner end
        op=1.0
        if kk<0: op=max(0,1+kk)
        if kk>n-1: op=max(0,n-kk)
        c=col(u)
        w=20
        body+=f'<rect x="{512-s/2:.2f}" y="{512-s/2:.2f}" width="{s:.2f}" height="{s:.2f}" rx="{max(6,s*0.04):.2f}" fill="rgb({c[0]},{c[1]},{c[2]})" fill-opacity="{0.07*op:.3f}" stroke="rgb({c[0]},{c[1]},{c[2]})" stroke-width="{w}" stroke-opacity="{op:.3f}" stroke-linejoin="round" transform="rotate({rot:.2f} 512 512)"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">{body}</svg>'
os.makedirs('f',exist_ok=True)
open('static.svg','w').write(frame(0))
subprocess.run(['rsvg-convert','-w','1024','-h','1024','static.svg','-o','static.png'],check=True)
N=48
for i in range(N):
    open('f/a.svg','w').write(frame(i/N,'#0f172a'))
    subprocess.run(['rsvg-convert','-w','512','-h','512','f/a.svg','-o',f'f/d{i:02d}.png'],check=True)
    open('f/b.svg','w').write(frame(i/N,'#ffffff'))
    subprocess.run(['rsvg-convert','-w','512','-h','512','f/b.svg','-o',f'f/w{i:02d}.png'],check=True)
