"""One-off: P13 branding carousel, bold/energetic version (owner asked for a different, more energetic look)."""
import sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fvlib as f
import fvt as t

SL = '2026-12-04-p13-branding-bold'
f.TOTAL = 4
F = lambda k: SL + '-s%d.dc.html' % k
BASE = "position: relative; overflow: hidden; width: 1080px; height: 1350px; box-sizing: border-box; " + f.FONT + "; "
f.ROOT['bd'] = BASE + "color: #fff; background: radial-gradient(900px 700px at 100% 0%, rgba(134,214,171,0.28), rgba(134,214,171,0) 62%), linear-gradient(165deg, #07352D 0%, #0B4A3E 55%, #0F5A49 100%)"
f.ROOT['bm'] = BASE + "color: #0F2A22; background: radial-gradient(800px 620px at 0% 100%, rgba(255,255,255,0.40), rgba(255,255,255,0) 62%), linear-gradient(160deg, #A6EBC8 0%, #86D6AB 52%, #6CC596 100%)"
f.ROOT['by'] = BASE + "color: #0F2A22; background: linear-gradient(160deg, #FFE371 0%, #FFD23F 55%, #FFC51F 100%)"
f.PROPS['bd'] = f.PROPS['dark']; f.PROPS['bm'] = f.PROPS['mint']; f.PROPS['by'] = f.PROPS['mint']
YEL, COR, SKY, VIO, MIN = '#FFD23F', '#FF6B57', '#4CC9F0', '#9B8CFF', '#86D6AB'

STAR = '<svg width="%d" height="%d" viewBox="0 0 40 40" fill="%s"><path d="M20 0 C21.5 13 27 18.5 40 20 C27 21.5 21.5 27 20 40 C18.5 27 13 21.5 0 20 C13 18.5 18.5 13 20 0 Z"/></svg>'
def star(s, c): return STAR % (s, s, c)
def A(style, inner=''): return '<div style="position: absolute; %s">%s</div>\n' % (style, inner)
def bar(theme, cur, right): return A('left: 88px; right: 88px; bottom: 88px', f.bottom(theme, cur, right))
def LOGO(theme): return A('left: 88px; top: 88px', f.logo(theme))

# ---- slide 1: cover
ticker = ''.join('<span style="display: inline-flex; align-items: center; gap: 34px; margin-right: 34px">Sound the part.%s</span>' % star(46, '#0F2A22') for _ in range(3))
body = (LOGO('dark')
  + A('left: -120px; top: 690px; width: 1400px; transform: rotate(5deg); box-sizing: border-box; border: 5px solid #FF6B57; height: 170px')
  + A('left: -80px; top: 668px; width: 1300px; height: 170px; transform: rotate(-5deg); background: #FFD23F; overflow: hidden; display: flex; align-items: center; white-space: nowrap; font-size: 88px; font-weight: 800; letter-spacing: -0.02em; text-transform: uppercase; color: #0F2A22', '<div style="padding-left: 60px; display: flex; align-items: center">' + ticker + '</div>')
  + A('left: 88px; top: 232px; font-size: 172px; line-height: 0.95; font-weight: 800; letter-spacing: -0.035em; text-transform: uppercase; color: #fff', 'Look the<br>part.')
  + A('left: 88px; top: 960px; width: 640px; font-size: 46px; line-height: 1.25; font-weight: 800; color: #fff', 'Your colours. Your voice. <span style="color: #FFD23F">Your look.</span>')
  + A('right: 80px; top: 905px; width: 230px; height: 230px; border-radius: 230px; background: #FF6B57; transform: rotate(10deg); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px; color: #0F2A22; font-size: 28px; font-weight: 800; letter-spacing: 0.14em; text-transform: uppercase',
      t.ico('palette', 92, '#0F2A22', 2.2) + '<div>Branding</div>')
  + A('left: 915px; top: 140px', star(110, '#4CC9F0'))
  + A('left: 975px; top: 300px; width: 54px; height: 54px; border-radius: 54px; background: #9B8CFF')
  + A('left: 880px; top: 410px; width: 92px; height: 92px; border-radius: 92px; box-sizing: border-box; border: 8px solid #FFD23F')
  + A('left: 990px; top: 470px', star(50, '#86D6AB'))
  + bar('dark', 1, f.swipe('dark')))
f.page2('bd', 'dark', 'Fitvox Global – Branding bold (1/4)', body, F(1))

# ---- slide 2: brand kit tiles (mint)
tiles = [('palette', 'Logo and colours', '01', -2, '#FF6B57'), ('edit', 'Tone of voice', '02', 2, '#FFD23F'), ('id', 'Cards and documents', '03', 2, '#9B8CFF'), ('globe', 'Website and social', '04', -2, '#4CC9F0')]
cards = ''
for i, (ic, lab, n, rot, col) in enumerate(tiles):
    x = 88 + (i % 2) * 460; y = 575 + (i // 2) * 322
    cards += A('left: %dpx; top: %dpx; width: 444px; height: 302px; box-sizing: border-box; padding: 34px; border-radius: 44px; background: %s; transform: rotate(%ddeg); display: flex; flex-direction: column; justify-content: space-between; box-shadow: 0 26px 50px -22px rgba(6,30,25,0.55)' % (x, y, col, rot),
               '<div style="display: flex; justify-content: space-between; align-items: center"><div style="width: 92px; height: 92px; border-radius: 92px; background: #0F2A22; display: flex; align-items: center; justify-content: center">%s</div>'
               '<div style="font-size: 76px; font-weight: 800; letter-spacing: -0.04em; color: rgba(15,42,34,0.30)">%s</div></div>'
               '<div style="font-size: 44px; line-height: 1.1; font-weight: 800; letter-spacing: -0.02em; color: #0F2A22">%s</div>' % (t.ico(ic, 46, '#fff', 2.4), n, lab))
body = (LOGO('mint')
  + A('left: 88px; top: 220px; font-size: 26px; font-weight: 800; letter-spacing: 0.2em; text-transform: uppercase; color: #14573C', 'Your brand kit')
  + A('left: 88px; top: 268px; font-size: 122px; line-height: 0.95; font-weight: 800; letter-spacing: -0.04em; text-transform: uppercase; color: #0F2A22', 'Build<br>it all.')
  + A('right: 88px; top: 150px', star(150, '#FF6B57'))
  + cards + bar('mint', 2, f.sitetag('mint').replace('{{accent}}', '#0F2A22')))
f.page2('bm', 'mint', 'Fitvox Global – Branding bold (2/4)', body, F(2))

# ---- slide 3: consistency checklist (dark)
rows = ['One logo, used the same way', 'Two or three brand colours', 'One or two fonts', 'A short tagline', 'A voice that sounds like you']
lst = ''
for i, r in enumerate(rows):
    off = 0 if i % 2 == 0 else 56
    lst += A('left: %dpx; top: %dpx; width: 860px; height: 108px; box-sizing: border-box; padding: 0 34px 0 22px; border-radius: 108px; background: %s; display: flex; align-items: center; gap: 24px; color: %s; font-size: 36px; font-weight: 800; letter-spacing: -0.01em' % (88 + off - (28 if off else 0), 575 + i * 124, ['#86D6AB', '#FFD23F', '#FF6B57', '#4CC9F0', '#9B8CFF'][i], '#0F2A22'),
             '<div style="flex: none; width: 76px; height: 76px; border-radius: 76px; background: #0F2A22; display: flex; align-items: center; justify-content: center">%s</div><div>%s</div>' % (t.ico('shield', 40, '#fff', 2.6), r))
body = (LOGO('dark')
  + A('left: 88px; top: 220px; font-size: 26px; font-weight: 800; letter-spacing: 0.2em; text-transform: uppercase; color: #86D6AB', 'Keep it consistent')
  + A('left: 88px; top: 268px; font-size: 116px; line-height: 0.95; font-weight: 800; letter-spacing: -0.04em; text-transform: uppercase; color: #fff', 'Same look.<br><span style="color: #86D6AB">Everywhere.</span>')
  + lst + bar('dark', 3, f.sitetag('dark').replace('{{accent}}', '#86D6AB')))
f.page2('bd', 'dark', 'Fitvox Global – Branding bold (3/4)', body, F(3))

# ---- slide 4: CTA (yellow)
body = (LOGO('mint')
  + A('right: -140px; top: 820px; width: 470px; height: 470px; border-radius: 470px; background: #FF6B57')
  + A('right: 170px; top: 1000px; width: 140px; height: 140px; border-radius: 140px; background: #86D6AB')
  + A('right: -70px; top: 690px; width: 300px; height: 300px; border-radius: 300px; box-sizing: border-box; border: 9px solid #9B8CFF')
  + A('right: 96px; top: 180px', star(120, '#0F2A22'))
  + A('right: 250px; top: 120px', star(56, '#4CC9F0'))
  + A('left: 88px; top: 230px; font-size: 26px; font-weight: 800; letter-spacing: 0.2em; text-transform: uppercase; color: #14573C', 'Let’s talk')
  + A('left: 88px; top: 285px; font-size: 132px; line-height: 0.95; font-weight: 800; letter-spacing: -0.04em; text-transform: uppercase; color: #0F2A22', 'Make them<br>remember<br>you.')
  + A('left: 88px; top: 760px', t.pill('mint'))
  + A('left: 88px; top: 905px', t.contacts('mint'))
  + bar('mint', 4, t.save_later('mint')))
f.page2('by', 'mint', 'Fitvox Global – Branding bold (4/4)', body, F(4))

R = '/home/claude/fitvoxglobal-post/'
for k in (1, 2, 3, 4):
    out = R + 'posters/%s-s%d.jpg' % (SL, k)
    r = subprocess.run(['python3', R + 'tools/render_poster.py', f.PROJ + F(k), out], capture_output=True, text=True)
    print(k, r.returncode, r.stderr.strip()[-300:])
