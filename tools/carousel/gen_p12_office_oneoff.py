"""One-off: P12 Small Business Relief with the owner's office photo (cover + CTA). Only for this post."""
import sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fvlib as f
import fvt as t

f.PH['office'] = ('00000000000000000000000000000000', 'photos/cast-office-team.jpg')
SL = '2026-12-03-p12-sbr-office'
f.TOTAL = 4
F = lambda k: SL + '-s%d.dc.html' % k

# slide 1: photo cover
img = f.photo('office', 'position: absolute; left: 0; top: 150px; width: 1080px; height: 1350px; object-fit: cover; object-position: 50% 100%; display: block',
              'Fitvox Global consultants standing in a bright Dubai office with the team at work behind them')
top = '<div style="position: absolute; left: 0; top: 0; width: 1080px; height: 900px; background: linear-gradient(180deg, rgba(5,38,30,0.96) 0%, rgba(5,38,30,0.90) 38%, rgba(5,38,30,0.62) 66%, rgba(5,38,30,0) 100%)"></div>\n'
body = img + '\n' + top + f.BOTTOM_FADE + f.topblock('dark', 'Corporate tax', ['Small', 'Business', 'Relief.'], size=108, gap=64) + f.bottom('dark', 1, f.swipe('dark'))
f.page2('photo', 'photo', 'Fitvox Global – Small Business Relief (1/4)', body, F(1))

# slide 4: CTA over the same office
img = f.photo('office', 'position: absolute; left: 0; top: 330px; width: 1080px; height: 1350px; object-fit: cover; object-position: 50% 100%; display: block',
              'Four Fitvox Global consultants standing in a Dubai office, ready to help')
scrim = '<div style="position: absolute; left: 0; top: 0; width: 1080px; height: 960px; background: linear-gradient(180deg, rgba(8,52,45,1) 0%, rgba(8,52,45,0.97) 55%, rgba(8,52,45,0.55) 82%, rgba(8,52,45,0) 100%)"></div>\n'
head = ('<div style="position: relative; display: flex; flex-direction: column; gap: 44px">' + f.topblock('dark', 'Let’s talk', ['Not sure if', 'you qualify?'], size=100, gap=56)
        + t.pill('dark') + t.contacts('dark') + '</div>\n')
body = img + '\n' + scrim + f.BOTTOM_FADE + head + f.bottom('dark', 4, t.save_later('dark'))
f.page2('photo', 'photo', 'Fitvox Global – Small Business Relief (4/4)', body, F(4))

# render slides 1 and 4; slides 2 and 3 are the already approved ones
R = '/home/claude/fitvoxglobal-post/'
for k in (1, 4):
    out = R + 'posters/%s-s%d.jpg' % (SL, k)
    r = subprocess.run(['python3', R + 'tools/render_poster.py', f.PROJ + F(k), out], capture_output=True, text=True)
    print(k, r.returncode, r.stdout.strip()[-60:], r.stderr.strip()[-300:])
