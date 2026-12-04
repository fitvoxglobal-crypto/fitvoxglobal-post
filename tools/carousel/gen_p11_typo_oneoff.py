"""One-off: P11 document clearing carousel with a typographic cover (the team cover photo was already used on earlier posts)."""
import sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fvlib as f
import fvt as t

SL = '2026-12-04-p11-paperwork'
f.TOTAL = 4
F = lambda k: SL + '-s%d.dc.html' % k
t.cover_typo('mint', 'Document clearing', ['Stuck in', 'paperwork?'], F(1), 'Fitvox Global – Document clearing (1/4)', size=112,
             art=t.art_icon('mint', 'doc', size=420, right=60, top=170, op=0.28))
t.content('dark', 'What we can take on', ['Off your', 'plate.'], t.checklist(['Licence applications and renewals', 'Visa and Emirates ID steps', 'Document attestation', 'Government portal submissions', 'Follow-ups and status updates'], 'dark', note='Services vary by authority.'), 2, F(2), 'Fitvox Global – Document clearing (2/4)', who='woman')
t.content('cream', 'Why it helps', ['Less', 'hassle.'], t.cards4([('doc', 'Papers prepared right'), ('clock', 'Less waiting in queues'), ('stamp', 'Clear status updates'), ('shield', 'Deadlines tracked')], 'cream'), 3, F(3), 'Fitvox Global – Document clearing (3/4)', who='man')
t.cta_typo('dark', 'Let’s talk', ['Skip the', 'paperwork.'], 4, F(4), 'Fitvox Global – Document clearing (4/4)', art=t.art_rings('dark', cx=900, cy=1060, radii=(200, 330, 470), op=(0.36, 0.24, 0.12)))

R = '/home/claude/fitvoxglobal-post/'
for k in (1, 2, 3, 4):
    out = R + 'posters/%s-s%d.jpg' % (SL, k)
    r = subprocess.run(['python3', R + 'tools/render_poster.py', f.PROJ + F(k), out], capture_output=True, text=True)
    print(k, r.returncode, r.stderr.strip()[-300:])
