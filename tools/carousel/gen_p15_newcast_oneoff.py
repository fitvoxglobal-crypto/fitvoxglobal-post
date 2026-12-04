"""One-off: P15 quiz carousel using the two new team portraits (the old pair CTA photo was already used on the bank post)."""
import sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fvlib as f
import fvt as t

SL = '2026-12-04-p15-quiz-v2'
f.TOTAL = 4
F = lambda k: SL + '-s%d.dc.html' % k
f.PH['nw'] = ('a1b2c3d4e5f60718293a4b5c6d7e8f90', 'photos/cast-new-woman.jpg')
f.PH['nm'] = ('0f9e8d7c6b5a49382716f5e4d3c2b1a0', 'photos/cast-new-man.jpg')
WOM = 'Smiling Fitvox Global consultant in a dark green blazer'
MAN = 'Smiling Fitvox Global consultant in a charcoal suit'

def med(key, ring, x, y, d, alt):
    return ('<div style="position: absolute; left: %dpx; top: %dpx; width: %dpx; height: %dpx; border-radius: %dpx; overflow: hidden; box-sizing: border-box; border: 6px solid %s; background: #dfe9e4; box-shadow: 0 18px 36px -18px rgba(2,24,20,0.55)">%s</div>\n'
            % (x, y, d, d, d, ring, f.photo(key, 'width: 100%; height: 100%; object-fit: cover; display: block', alt)))

def badge(who, theme):
    ring = '{{accent}}' if theme != 'mint' else '#0F2A22'
    return med('nw' if who == 'woman' else 'nm', ring, 712, 150, 280, WOM if who == 'woman' else MAN)
t.badge = badge

t.cover_typo('mint', 'Quick quiz', ['Ready to', 'launch?'], F(1), 'Fitvox Global – Ready to launch quiz (1/4)', size=124,
             art=t.art_numeral('mint', '?', right=60, top=250, size=760, op=0.16))
t.content('cream', 'Questions 1 to 4', ['Yes or', 'not yet?'], t.quiz(['Do you know your business activity?', 'Have you picked mainland or free zone?', 'Is your trade name idea checked?', 'Do you have a budget range in mind?'], 'cream'), 2, F(2), 'Fitvox Global – Ready to launch quiz (2/4)', who='woman')
t.content('dark', 'Questions 5 to 8', ['Keep', 'going.'], t.quiz(['Are your documents ready?', 'Do you know how many visas you need?', 'Have you planned your bank account?', 'Do you know your tax duties?'], 'dark', start=5), 3, F(3), 'Fitvox Global – Ready to launch quiz (3/4)', who='man')
t.cta_typo('dark', 'Let’s talk', ['Mostly “not yet”?', 'We can help.'], 4, F(4), 'Fitvox Global – Ready to launch quiz (4/4)', size=92,
           art=t.art_rings('dark', cx=900, cy=1060, radii=(200, 330, 470), op=(0.36, 0.24, 0.12))
               + med('nw', '#86D6AB', 560, 860, 270, WOM) + med('nm', '#86D6AB', 730, 900, 270, MAN))

R = '/home/claude/fitvoxglobal-post/'
for k in (1, 2, 3, 4):
    out = R + 'posters/%s-s%d.jpg' % (SL, k)
    r = subprocess.run(['python3', R + 'tools/render_poster.py', f.PROJ + F(k), out], capture_output=True, text=True)
    print(k, r.returncode, r.stderr.strip()[-300:])
