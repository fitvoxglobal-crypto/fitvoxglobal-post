import sys, subprocess, glob, os
# usage: render.py slug1 slug2 ...   (renders every project/<slug>-sK.dc.html into repo posters/)
P='/home/claude/fitvox/project/'; R='/home/claude/fitvoxglobal-post/'
for slug in sys.argv[1:]:
    for src in sorted(glob.glob(P+slug+'-s*.dc.html')):
        k=os.path.basename(src).split('-s')[-1].split('.')[0]
        out=R+'posters/%s-s%s.jpg'%(slug,k)
        r=subprocess.run(['python3',R+'tools/render_poster.py',src,out],capture_output=True,text=True)
        print(os.path.basename(out), r.returncode, r.stdout.strip()[-40:], r.stderr.strip()[-200:])
