"""One-off: P11 document clearing carousel, bold paper-and-stamp design with two new team portraits."""
import sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fvlib as f
import fvt as t

SL = '2026-12-04-p11-paperwork-v4'
f.TOTAL = 4
F = lambda k: SL + '-s%d.dc.html' % k
BASE = "position: relative; overflow: hidden; width: 1080px; height: 1350px; box-sizing: border-box; " + f.FONT + "; "
f.ROOT['pd'] = BASE + "color: #fff; background: radial-gradient(900px 700px at 100% 0%, rgba(134,214,171,0.26), rgba(134,214,171,0) 62%), linear-gradient(165deg, #07352D 0%, #0B4A3E 55%, #0F5A49 100%)"
f.ROOT['pm'] = BASE + "color: #0F2A22; background: radial-gradient(800px 620px at 0% 100%, rgba(255,255,255,0.40), rgba(255,255,255,0) 62%), linear-gradient(160deg, #A6EBC8 0%, #86D6AB 52%, #6CC596 100%)"
f.ROOT['pc'] = BASE + "color: #0F2A22; background: radial-gradient(800px 620px at 100% 0%, rgba(134,214,171,0.35), rgba(134,214,171,0) 62%), linear-gradient(160deg, #FBF9F2 0%, #F1EEDF 100%)"
f.PROPS['pd'] = f.PROPS['dark']; f.PROPS['pm'] = f.PROPS['mint']; f.PROPS['pc'] = f.PROPS['cream']

f.PH['nw'] = ('a1b2c3d4e5f60718293a4b5c6d7e8f90', 'photos/cast-new-woman.jpg')
f.PH['nm'] = ('0f9e8d7c6b5a49382716f5e4d3c2b1a0', 'photos/cast-new-man.jpg')
def med(key, ring, x, y, d, alt):
    return A('left: %dpx; top: %dpx; width: %dpx; height: %dpx; border-radius: %dpx; overflow: hidden; box-sizing: border-box; border: 6px solid %s; background: #dfe9e4; box-shadow: 0 18px 36px -18px rgba(2,24,20,0.55)' % (x, y, d, d, d, ring),
             f.photo(key, 'width: 100%; height: 100%; object-fit: cover; display: block', alt))
WOM = 'Smiling Fitvox Global consultant in a dark green blazer'
MAN = 'Smiling Fitvox Global consultant in a charcoal suit'

STAR = '<svg width="%d" height="%d" viewBox="0 0 40 40" fill="%s"><path d="M20 0 C21.5 13 27 18.5 40 20 C27 21.5 21.5 27 20 40 C18.5 27 13 21.5 0 20 C13 18.5 18.5 13 20 0 Z"/></svg>'
def star(s, c): return STAR % (s, s, c)
def A(style, inner=''): return '<div style="position: absolute; %s">%s</div>\n' % (style, inner)
def bar(theme, cur, right): return A('left: 88px; right: 88px; bottom: 88px', f.bottom(theme, cur, right))
def LOGO(theme): return A('left: 88px; top: 88px', f.logo(theme))
def CHECK(sz, c, sw=3.2): return '<svg width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>' % (sz, sz, c, sw)
def sheet(x, y, rot, fill, w=420, h=500, lines=True):
    ln = ''.join('<div style="height: 14px; border-radius: 7px; background: rgba(15,42,34,0.12); width: %d%%; margin-bottom: 22px"></div>' % wd for wd in (62, 100, 92, 100, 78, 96, 54)) if lines else ''
    return A('left: %dpx; top: %dpx; width: %dpx; height: %dpx; border-radius: 34px; background: %s; transform: rotate(%ddeg); box-shadow: 0 34px 60px -26px rgba(2,24,20,0.7); box-sizing: border-box; padding: 54px 46px' % (x, y, w, h, fill, rot), ln)
def stamp(x, y, sz, rot, fill='#86D6AB', ink='#0F2A22', ring='#0F5A49'):
    return A('left: %dpx; top: %dpx; width: %dpx; height: %dpx; border-radius: %dpx; background: %s; transform: rotate(%ddeg); box-sizing: border-box; border: 6px solid %s; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; color: %s; font-size: %dpx; font-weight: 800; letter-spacing: 0.14em; text-transform: uppercase; box-shadow: 0 18px 36px -16px rgba(2,24,20,0.6)' % (x, y, sz, sz, sz, fill, rot, ring, ink, int(sz * 0.115)),
             CHECK(int(sz * 0.42), ink) + '<div>Cleared</div>')

# ---- slide 1: cover (dark)
body = (LOGO('dark')
  + A('left: 88px; top: 212px; font-size: 26px; font-weight: 800; letter-spacing: 0.2em; text-transform: uppercase; color: #86D6AB', 'Document clearing')
  + A('left: 88px; top: 262px; font-size: 128px; line-height: 0.95; font-weight: 800; letter-spacing: -0.04em; text-transform: uppercase; color: #fff', 'Stuck in<br><span style="color: #86D6AB">paperwork?</span>')
  + sheet(430, 660, -8, '#CDEBDD')
  + sheet(500, 625, 5, '#F6F5EF')
  + sheet(560, 590, -2, '#FFFFFF')
  + stamp(530, 850, 220, -14)
  + A('left: 88px; top: 770px; width: 320px; font-size: 40px; line-height: 1.2; font-weight: 800; color: #fff', 'Licences.<br>Visas.<br>Attestation.<br><span style="color: #86D6AB">Handled.</span>')
  + med('nw', '#86D6AB', 800, 120, 150, WOM)
  + med('nm', '#86D6AB', 900, 150, 150, MAN)
  + bar('dark', 1, f.swipe('dark')))
f.page2('pd', 'dark', 'Fitvox Global – Document clearing v4 (1/4)', body, F(1))

# ---- slide 2: what we can take on (cream)
items = ['Licence applications and renewals', 'Visa and Emirates ID steps', 'Document attestation', 'Government portal submissions', 'Follow-ups and status updates']
rows = ''
for i, it in enumerate(items):
    y = 560 + i * 116
    rows += A('left: 88px; top: %dpx; width: 904px; height: 96px; border-radius: 48px; background: #fff; box-shadow: 0 18px 36px -22px rgba(15,42,34,0.35); display: flex; align-items: center; gap: 26px; padding-left: 24px; box-sizing: border-box; font-size: 38px; font-weight: 800; letter-spacing: -0.02em; color: #0F2A22' % y,
              '<div style="width: 56px; height: 56px; border-radius: 56px; background: #0F5A49; display: flex; align-items: center; justify-content: center">%s</div><div>%s</div>' % (CHECK(30, '#86D6AB'), it))
body = (LOGO('cream')
  + A('left: 88px; top: 212px; font-size: 26px; font-weight: 800; letter-spacing: 0.2em; text-transform: uppercase; color: #14573C', 'What we can take on')
  + A('left: 88px; top: 262px; font-size: 128px; line-height: 0.95; font-weight: 800; letter-spacing: -0.04em; text-transform: uppercase; color: #0F2A22', 'Off your<br><span style="color: #1E8C62">plate.</span>')
  + med('nw', '#86D6AB', 760, 140, 240, WOM)
  + rows
  + A('left: 88px; top: 1150px; font-size: 26px; font-weight: 600; color: rgba(15,42,34,0.6)', 'Services vary by authority.')
  + bar('cream', 2, t.sitetag('cream')))
f.page2('pc', 'cream', 'Fitvox Global – Document clearing v4 (2/4)', body, F(2))

# ---- slide 3: why it helps (mint)
tiles = [('doc', 'Papers prepared right', -1.5), ('clock', 'Less waiting in queues', 1.5), ('stamp', 'Clear status updates', 1.5), ('shield', 'Deadlines tracked', -1.5)]
tl = ''
for i, (ic, lab, rot) in enumerate(tiles):
    x = 88 + (i % 2) * 468; y = 600 + (i // 2) * 286
    tl += A('left: %dpx; top: %dpx; width: 436px; height: 254px; border-radius: 44px; background: #0F2A22; transform: rotate(%sdeg); box-sizing: border-box; padding: 34px; display: flex; flex-direction: column; justify-content: space-between; box-shadow: 0 26px 50px -22px rgba(6,30,25,0.6)' % (x, y, rot),
            '<div style="width: 84px; height: 84px; border-radius: 84px; background: #86D6AB; display: flex; align-items: center; justify-content: center">%s</div><div style="font-size: 42px; line-height: 1.1; font-weight: 800; letter-spacing: -0.02em; color: #fff">%s</div>' % (t.ico(ic, 44, '#0F2A22', 2.4), lab))
body = (LOGO('mint')
  + A('left: 88px; top: 212px; font-size: 26px; font-weight: 800; letter-spacing: 0.2em; text-transform: uppercase; color: #14573C', 'Why it helps')
  + A('left: 88px; top: 262px; font-size: 140px; line-height: 0.95; font-weight: 800; letter-spacing: -0.04em; text-transform: uppercase; color: #0F2A22', 'Less<br>hassle.')
  + med('nm', '#0F2A22', 760, 140, 240, MAN)
  + tl
  + bar('mint', 3, t.sitetag('mint')))
f.page2('pm', 'mint', 'Fitvox Global – Document clearing v4 (3/4)', body, F(3))

# ---- slide 4: CTA (dark)
body = (LOGO('dark')
  + A('left: 88px; top: 212px; font-size: 26px; font-weight: 800; letter-spacing: 0.2em; text-transform: uppercase; color: #86D6AB', 'Let’s talk')
  + A('left: 88px; top: 262px; font-size: 118px; line-height: 0.95; font-weight: 800; letter-spacing: -0.04em; text-transform: uppercase; color: #fff', 'Skip the<br><span style="color: #86D6AB">paperwork.</span>')
  + A('left: 88px; top: 600px', t.pill('dark'))
  + A('left: 88px; top: 745px', t.contacts('dark'))
  + med('nw', '#86D6AB', 730, 585, 190, WOM)
  + med('nm', '#86D6AB', 850, 625, 190, MAN)
  + stamp(700, 880, 250, 12)
  + bar('dark', 4, t.save_later('dark')))
f.page2('pd', 'dark', 'Fitvox Global – Document clearing v4 (4/4)', body, F(4))

R = '/home/claude/fitvoxglobal-post/'
for k in (1, 2, 3, 4):
    out = R + 'posters/%s-s%d.jpg' % (SL, k)
    r = subprocess.run(['python3', R + 'tools/render_poster.py', f.PROJ + F(k), out], capture_output=True, text=True)
    print(k, r.returncode, r.stderr.strip()[-300:])
