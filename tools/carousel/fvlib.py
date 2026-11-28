import sys

PROJ = '/home/claude/fitvox/project/'
TOTAL = 4
LOGO_W = '/_blob/f043bd966aa8244868feba590904b4f6'
LOGO_D = '/_blob/3cb9a901f7c326e8ea2d3c40d5afad39'

HEAD = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>%(title)s</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{margin:0}
</style>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;700;800&amp;family=Montserrat:ital,wght@1,800&amp;display=swap">
</helmet>
'''
TAIL = '''</x-dc>
<script type="text/x-dc" data-dc-script data-props='%(props)s'>
class Component extends DCLogic {
renderVals() {
return { accent: this.props.accent ?? '%(default)s' };
}
}
</script>
</body>
</html>
'''
FONT = "font-family: 'Plus Jakarta Sans', system-ui, sans-serif"
ROOT = {
 'dark': ("position: relative; overflow: hidden; width: 1080px; height: 1350px; box-sizing: border-box; padding: 88px; display: flex; flex-direction: column; justify-content: space-between; " + FONT + "; color: #ffffff; "
          "background: radial-gradient(820px 640px at 88% 8%, rgba(134,214,171,0.20), rgba(134,214,171,0) 65%), linear-gradient(165deg, #10251F 0%, #1D3F37 52%, #2A5749 100%)"),
 'cream': ("position: relative; overflow: hidden; width: 1080px; height: 1350px; box-sizing: border-box; padding: 88px; display: flex; flex-direction: column; justify-content: space-between; " + FONT + "; color: #10251F; "
           "background: radial-gradient(780px 620px at 92% 4%, rgba(134,214,171,0.42), rgba(134,214,171,0) 66%), linear-gradient(170deg, #F8F5EE 0%, #F1EDE3 100%)"),
 'mint': ("position: relative; overflow: hidden; width: 1080px; height: 1350px; box-sizing: border-box; padding: 88px; display: flex; flex-direction: column; justify-content: space-between; " + FONT + "; color: #0F2A22; "
          "background: radial-gradient(760px 600px at 92% 4%, rgba(255,255,255,0.38), rgba(255,255,255,0) 66%), linear-gradient(165deg, #9DE3C0 0%, #86D6AB 55%, #74C99B 100%)"),
}
PROPS = {
 'dark': ('{"accent":{"editor":"color","default":"#86D6AB","options":["#86D6AB","#6FCF97","#B7F0CE"]},"$preview":{"width":1080,"height":1350}}', '#86D6AB'),
 'cream': ('{"accent":{"editor":"color","default":"#1B6B4B","options":["#1B6B4B","#2A7F5B","#0F5A3C"]},"$preview":{"width":1080,"height":1350}}', '#1B6B4B'),
 'mint': ('{"accent":{"editor":"color","default":"#14573C","options":["#14573C","#0F4A33","#1E6B4B"]},"$preview":{"width":1080,"height":1350}}', '#14573C'),
}
INK = {'dark': '255,255,255', 'cream': '16,37,31', 'mint': '15,42,34'}
HEADC = {'dark': '#ffffff', 'cream': '#10251F', 'mint': '#0F2A22'}

def logo(theme):
    if theme == 'dark':
        return '<div style="position: relative; display: flex; align-items: center"><img src="%s" alt="Fitvox Global" style="width: 300px; height: auto; display: block"></div>\n' % LOGO_W
    return '<div style="position: relative; display: flex; align-items: center"><img data-logo="dark" src="%s" alt="Fitvox Global" style="width: 300px; height: auto; display: block"></div>\n' % LOGO_D

def headline(theme, eyebrow, lines, accent_line, size=108):
    h = '<br>'.join(lines[:-1] + ['<span style="color: {{accent}}">%s</span>' % lines[-1]]) if accent_line else '<br>'.join(lines)
    return ('<div style="position: relative; display: flex; flex-direction: column; gap: 30px">'
            '<div style="font-size: 26px; font-weight: 700; letter-spacing: 0.2em; text-transform: uppercase; color: {{accent}}">%s</div>'
            '<h1 style="margin: 0; font-weight: 800; font-size: %dpx; line-height: 1.1; letter-spacing: -0.025em; color: %s">%s</h1></div>\n') % (eyebrow, size, HEADC[theme], h)

def topblock(theme, eyebrow, lines, size=108, gap=64):
    return ('<div style="position: relative; display: flex; flex-direction: column; gap: %dpx">\n' % gap) + logo(theme) + headline(theme, eyebrow, lines, True, size) + '</div>\n'

def dashes(theme, cur):
    off = 'rgba(%s,0.26)' % INK[theme]
    d = ''.join('<div style="width: 56px; height: 6px; border-radius: 6px; background: %s"></div>' % ('{{accent}}' if i == cur else off) for i in range(1, TOTAL + 1))
    return '<div style="display: flex; gap: 10px; align-items: center">%s</div>' % d

ARROW = '<svg width="26" height="24" viewBox="0 0 26 24" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12 H21 M14 5 L21 12 L14 19"/></svg>'

def bottom(theme, cur, right=''):
    return '<div style="position: relative; display: flex; justify-content: space-between; align-items: center; height: 56px">' + dashes(theme, cur) + right + '</div>\n'

def swipe(theme):
    col = '#ffffff' if theme == 'dark' else '#10251F'
    return ('<div style="display: flex; align-items: center; gap: 16px"><div style="font-size: 24px; font-weight: 700; letter-spacing: 0.04em; color: %s">Swipe</div>'
            '<div style="width: 56px; height: 56px; border-radius: 56px; background: {{accent}}; display: flex; align-items: center; justify-content: center">%s</div></div>') % (col, ARROW % ('#10251F' if theme == 'dark' else '#ffffff'))

def sitetag(theme):
    return '<div style="font-size: 26px; font-weight: 800; color: {{accent}}">fitvoxglobal.com</div>'

def medallion(who, bg, ring='{{accent}}', s=0.58, hy=118):
    # 280px circle with a character bust; placed top-right
    origin = hy + 92 * s
    return ('<svg aria-hidden="true" width="280" height="280" viewBox="0 0 280 280" style="position: absolute; right: 88px; top: 150px">'
            '<defs><clipPath id="m"><circle cx="140" cy="140" r="138"/></clipPath></defs>'
            '<circle cx="140" cy="140" r="138" fill="%s"/><g clip-path="url(#m)">%s</g>'
            '<circle cx="140" cy="140" r="138" fill="none" stroke="%s" stroke-width="5"/></svg>\n') % (bg, char(who, 140, origin, s), ring)

def page(theme, title, body, fname):
    props, default = PROPS[theme]
    html = (HEAD % {'title': title}) + '<div style="%s">\n' % ROOT[theme] + body + '</div>\n' + (TAIL % {'props': props, 'default': default})
    open(PROJ + fname, 'w', encoding='utf-8').write(html)

# ---------------- photo version ----------------
PH = {
 'team': ('df423bf8d1f6a0106043d7562dbe02f6', 'photos/cast-team-cover.jpg'),
 'pair': ('0e5a85c6245063686d3229f2d3f7ce32', 'photos/cast-desk-pair.jpg'),
 'woman': ('a8457f56fa9762809a223c0980e46ce8', 'photos/cast-woman-portrait.jpg'),
 'man': ('5c95c681e6af30bed5c12ef0e9eb4dc4', 'photos/cast-man-portrait.jpg'),
}
ROOT['photo'] = ROOT['dark'].split('background:')[0] + 'background: linear-gradient(90deg, #0A3C34 0%, #052D28 100%)'
PROPS['photo'] = PROPS['dark']

def photo(key, style, alt):
    b, l = PH[key]
    return '<img src="/_blob/%s" data-local="%s" alt="%s" style="%s">' % (b, l, alt, style)

def photo_medallion(key, ring, zoom, fx, fy, alt):
    W = int(280 * zoom)
    left = int(140 - fx * W)
    top = min(0, int(135 - fy * W))
    img = photo(key, 'position: absolute; left: %dpx; top: %dpx; width: %dpx; height: %dpx; display: block' % (left, top, W, W), alt)
    return ('<div style="position: absolute; right: 88px; top: 150px; width: 280px; height: 280px; border-radius: 280px; overflow: hidden; background: #dfe9e4">' + img +
            '<div style="position: absolute; left: 0; top: 0; width: 280px; height: 280px; box-sizing: border-box; border-radius: 280px; border: 5px solid %s"></div></div>\n') % ring

def page2(root, theme_props, title, body, fname):
    props, default = PROPS[theme_props]
    html = (HEAD % {'title': title}) + '<div style="%s">\n' % ROOT[root] + body + '</div>\n' + (TAIL % {'props': props, 'default': default})
    open(PROJ + fname, 'w', encoding='utf-8').write(html)

BOTTOM_FADE = ('<div style="position: absolute; left: 0; bottom: 0; width: 1080px; height: 330px; background: linear-gradient(0deg, rgba(6,30,25,0.97) 0%, rgba(6,30,25,0.84) 30%, rgba(6,30,25,0.46) 62%, rgba(6,30,25,0) 100%)"></div>\n')
