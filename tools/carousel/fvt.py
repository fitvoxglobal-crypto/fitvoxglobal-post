"""Fitvox slide templates (cover, content, CTA) built on fvlib helpers."""
import fvlib as f
from fvlib import (PH, ROOT, PROPS, logo, headline, topblock, bottom, swipe, sitetag, page, page2,
                   photo, photo_medallion, BOTTOM_FADE, ARROW)

INK = {'dark': '#ffffff', 'cream': '#10251F', 'mint': '#0F2A22'}
ACC = {'dark': '#86D6AB', 'cream': '#1B6B4B', 'mint': '#14573C'}
RGB = {'dark': '255,255,255', 'cream': '16,37,31', 'mint': '15,42,34'}

ICON = {
 'doc': '<path d="M12 5 H25 L31 11 V35 H12 Z"/><path d="M25 5 V11 H31"/><path d="M17 20 H26 M17 26 H26"/>',
 'diff': '<path d="M9 15 H31 M9 25 H31"/><path d="M24 8 L16 32"/>',
 'ask': '<circle cx="20" cy="20" r="14"/><path d="M15.5 16 Q15.5 11.5 20 11.5 Q24.5 11.5 24.5 16 Q24.5 19 20 21 V23.5"/><path d="M20 28.5 V29"/>',
 'clock': '<circle cx="20" cy="20" r="14"/><path d="M20 11 V20 L27 24"/>',
 'audit': '<circle cx="18" cy="18" r="11"/><path d="M26 26 L35 35"/><path d="M12 18 L16 22 L24 13"/>',
 'tax': '<path d="M31 9 L9 31"/><circle cx="13" cy="13" r="5"/><circle cx="27" cy="27" r="5"/>',
 'bank': '<path d="M5 15 L20 6 L35 15 Z"/><path d="M10 19 V30 M20 19 V30 M30 19 V30"/><path d="M5 34 H35"/>',
 'cart': '<path d="M5 8 H10 L14 26 H31 L34 13 H12"/><circle cx="16" cy="32" r="2.5"/><circle cx="29" cy="32" r="2.5"/>',
 'code': '<path d="M14 12 L6 20 L14 28 M26 12 L34 20 L26 28 M23 8 L17 32"/>',
 'folder': '<path d="M5 12 H16 L19 16 H35 V31 H5 Z"/>',
 'stamp': '<rect x="12" y="5" width="16" height="13" rx="3"/><path d="M7 24 H33 V31 H7 Z"/><path d="M20 18 V24"/>',
 'id': '<rect x="6" y="9" width="28" height="22" rx="3"/><circle cx="15" cy="18" r="3.5"/><path d="M9 27 Q15 21 21 27 M25 17 H31 M25 22 H31"/>',
 'edit': '<path d="M8 32 L10 24 L27 7 L33 13 L16 30 Z"/><path d="M24 10 L30 16"/>',
 'palette': '<path d="M20 5 C11 5 5 11 5 19 C5 28 12 34 21 34 C24 34 24 31 22 29 C20 27 22 24 25 24 H29 C33 24 35 22 35 19 C35 11 28 5 20 5 Z"/><circle cx="13" cy="17" r="1.2"/><circle cx="19" cy="12" r="1.2"/><circle cx="26" cy="14" r="1.2"/>',
 'chat': '<path d="M7 10 H33 V25 H20 L12 32 V25 H7 Z"/>',
 'target': '<circle cx="20" cy="20" r="13"/><circle cx="20" cy="20" r="7"/><path d="M20 20 V20.5"/>',
 'shield': '<path d="M20 4 L34 9 V20 C34 28 28 33 20 37 C12 33 6 28 6 20 V9 Z"/><path d="M14 20 L19 25 L27 15"/>',
 'globe': '<circle cx="20" cy="20" r="13"/><path d="M7 20 H33"/><ellipse cx="20" cy="20" rx="6" ry="13"/>',
 'mail': '<rect x="7" y="11" width="26" height="18" rx="3"/><path d="M7 14 L20 24 L33 14"/>',
 'phone': '<path d="M12 8 Q9 8 9.5 12.5 Q11 26 27.5 30.5 Q32 31 32 28 L32 25 L26 23 L24 26 Q18 23 15 17 L17 15 L15 9 Z"/>',
 'bulb': '<path d="M14 26 C9 22 9 13 16 9 C23 5 31 10 30 18 C30 22 27 24 26 26 V29 H14 Z"/><path d="M15 33 H25"/>',
 'people': '<circle cx="14" cy="14" r="5"/><circle cx="28" cy="16" r="4"/><path d="M5 33 Q6 22 14 22 Q22 22 23 33 Z"/><path d="M25 25 Q32 24 35 33 H27"/>',
 'cal': '<rect x="6" y="9" width="28" height="25" rx="3"/><path d="M6 16 H34 M13 5 V12 M27 5 V12"/>',
 'camera': '<rect x="5" y="12" width="30" height="21" rx="3"/><circle cx="20" cy="22" r="5.5"/><path d="M14 12 L16 8 H24 L26 12"/>',
}


def ico(name, size=40, stroke=None, sw=3):
    return ('<svg width="%d" height="%d" viewBox="0 0 40 40" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round">%s</svg>'
            % (size, size, stroke or '#86D6AB', sw, ICON[name]))


def set_total(n):
    f.TOTAL = n


# ---------------------------------------------------------------- art
def art_rings(theme, cx=930, cy=300, radii=(200, 330, 470), op=(0.40, 0.26, 0.14), width=3):
    col = ACC[theme]
    c = ''.join('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-opacity="%s" stroke-width="%d"/>' % (cx, cy, r, col, o, width) for r, o in zip(radii, op))
    return '<svg aria-hidden="true" width="1080" height="1350" viewBox="0 0 1080 1350" style="position: absolute; left: 0; top: 0">%s</svg>\n' % c


def art_disc(theme, cx=930, cy=300, r=190, op=0.22):
    return ('<svg aria-hidden="true" width="1080" height="1350" viewBox="0 0 1080 1350" style="position: absolute; left: 0; top: 0">'
            '<circle cx="%d" cy="%d" r="%d" fill="%s" fill-opacity="%s"/></svg>\n') % (cx, cy, r, ACC[theme], op)


def art_numeral(theme, text, right=40, top=120, size=760, op=0.17):
    col = ACC[theme]
    return ('<div aria-hidden="true" style="position: absolute; right: %dpx; top: %dpx; font-size: %dpx; font-weight: 800; line-height: 1; letter-spacing: -0.05em; color: %s; opacity: %s">%s</div>\n'
            % (right, top, size, col, op, text))


def art_icon(theme, name, size=360, right=120, top=190, op=0.28):
    return ('<div aria-hidden="true" style="position: absolute; right: %dpx; top: %dpx; opacity: %s">%s</div>\n'
            % (right, top, op, ico(name, size, ACC[theme], 1.6)))


# ---------------------------------------------------------------- covers
def cover_typo(theme, eyebrow, lines, fname, title, size=108, art='', swipe_cue=True):
    hl = headline(theme, eyebrow, lines, True, size)
    body = art + logo(theme) + hl + bottom(theme, 1, swipe(theme) if swipe_cue else '')
    page(theme, title, body, fname)


def photo_circle(key, ring, size, zoom, fx, fy, right, bottom_, alt):
    W = int(size * zoom)
    half = size / 2
    left = int(half - fx * W)
    top = min(0, int(half - fy * W + 0.02 * size))
    img = photo(key, 'position: absolute; left: %dpx; top: %dpx; width: %dpx; height: %dpx; display: block' % (left, top, W, W), alt)
    return ('<div style="position: absolute; right: %dpx; bottom: %dpx; width: %dpx; height: %dpx; border-radius: %dpx; overflow: hidden; background: #dfe9e4">' % (right, bottom_, size, size, size) + img +
            '<div style="position: absolute; left: 0; top: 0; width: %dpx; height: %dpx; box-sizing: border-box; border-radius: %dpx; border: 6px solid %s"></div></div>\n' % (size, size, size, ring))


def cover_photo_team(eyebrow, lines, fname, title, size=100, alt='Three Fitvox Global consultants smiling behind a consultation desk in a Dubai office'):
    img = photo('team', 'position: absolute; left: 0; top: 0; width: 1080px; height: 1350px; object-fit: cover; display: block', alt)
    top = '<div style="position: absolute; left: 0; top: 0; width: 1080px; height: 620px; background: linear-gradient(180deg, rgba(5,38,30,0.5) 0%, rgba(5,38,30,0) 100%)"></div>\n'
    body = img + '\n' + top + BOTTOM_FADE + topblock('dark', eyebrow, lines, size=size, gap=64) + bottom('dark', 1, swipe('dark'))
    page2('photo', 'photo', title, body, fname)


# ---------------------------------------------------------------- content pieces
def title_block(theme, eyebrow, lines, size=108, gap=64):
    return topblock(theme, eyebrow, lines, size=size, gap=gap)


def badge(who, theme):
    ring = '{{accent}}' if theme != 'mint' else '#0F2A22'
    if who == 'woman':
        return photo_medallion('woman', ring, 1.3, 0.49, 0.30, 'Fitvox Global consultant smiling')
    return photo_medallion('man', ring, 1.25, 0.51, 0.33, 'Fitvox Global business advisor smiling')


def _dash(theme):
    return 'rgba(%s,0.2)' % RGB[theme]


def row_check(theme, label, sub=None, last=False, h=104):
    ink = INK[theme]
    icon_bg = '#86D6AB' if theme != 'mint' else '#0F2A22'
    icon_fg = '#10251F' if theme != 'mint' else '#86D6AB'
    subhtml = ('<div style="font-size: 27px; line-height: 1.3; font-weight: 500; color: rgba(%s,0.72); margin-top: 6px">%s</div>' % (RGB[theme], sub)) if sub else ''
    return ('<div style="display: flex; align-items: center; gap: 28px; min-height: %dpx; box-sizing: border-box; padding: 14px 0; %s">'
            '<div style="flex: none; width: 52px; height: 52px; border-radius: 52px; background: %s; display: flex; align-items: center; justify-content: center">'
            '<svg width="26" height="20" viewBox="0 0 26 20" fill="none" stroke="%s" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10 L10 17 L23 3"/></svg></div>'
            '<div style="flex: 1"><div style="font-size: 38px; line-height: 1.2; font-weight: 700; color: %s">%s</div>%s</div></div>\n'
            ) % (h, '' if last else 'border-bottom: 2px dashed %s' % _dash(theme), icon_bg, icon_fg, ink, label, subhtml)


def checklist(rows, theme, note=None, h=104):
    inner = ''.join(row_check(theme, r[0] if isinstance(r, tuple) else r, r[1] if isinstance(r, tuple) else None, i == len(rows) - 1, h) for i, r in enumerate(rows))
    if note:
        inner += '<div style="margin-top: 22px; font-size: 26px; font-weight: 600; color: rgba(%s,0.66)">%s</div>' % (RGB[theme], note)
    return '<div style="position: relative; display: flex; flex-direction: column">' + inner + '</div>\n'


def steps(items, theme, gap=26, big=False):
    num_bg = '#86D6AB' if theme != 'mint' else '#0F2A22'
    num_fg = '#10251F' if theme != 'mint' else '#86D6AB'
    out = ''
    for i, it in enumerate(items):
        label, sub = (it if isinstance(it, tuple) else (it, None))
        subhtml = ('<div style="font-size: 28px; line-height: 1.3; font-weight: 500; color: rgba(%s,0.72); margin-top: 8px">%s</div>' % (RGB[theme], sub)) if sub else ''
        d = 76 if big else 64
        out += ('<div style="display: flex; align-items: flex-start; gap: 30px">'
                '<div style="flex: none; width: %dpx; height: %dpx; border-radius: %dpx; background: %s; color: %s; display: flex; align-items: center; justify-content: center; font-size: %dpx; font-weight: 800">%s</div>'
                '<div style="flex: 1; padding-top: %dpx"><div style="font-size: %dpx; line-height: 1.2; font-weight: 700; color: %s">%s</div>%s</div></div>\n'
                ) % (d, d, d, num_bg, num_fg, 36 if big else 30, i + 1, 6 if big else 8, 42 if big else 38, INK[theme], label, subhtml)
    return '<div style="position: relative; display: flex; flex-direction: column; gap: %dpx">' % gap + out + '</div>\n'


def card_bg(theme):
    if theme == 'dark':
        return 'background: rgba(255,255,255,0.08); border: 2px solid rgba(134,214,171,0.35)'
    if theme == 'cream':
        return 'background: #ffffff; border: 2px solid rgba(16,37,31,0.08)'
    return 'background: rgba(248,246,240,0.94)'


def cards4(items, theme, h=262):
    """items: list of 4 (icon, label)"""
    circ_bg = '#0F2A22' if theme != 'dark' else '#86D6AB'
    circ_fg = '#86D6AB' if theme != 'dark' else '#10251F'
    txt = '#0F2A22' if theme != 'dark' else '#ffffff'

    def card(name, label):
        return ('<div style="flex: 1; box-sizing: border-box; height: %dpx; padding: 34px; border-radius: 36px; %s; display: flex; flex-direction: column; justify-content: space-between">'
                '<div style="width: 76px; height: 76px; border-radius: 76px; background: %s; display: flex; align-items: center; justify-content: center">%s</div>'
                '<div style="font-size: 34px; line-height: 1.2; font-weight: 700; color: %s">%s</div></div>') % (h, card_bg(theme), circ_bg, ico(name, 40, circ_fg), txt, label)
    return ('<div style="position: relative; display: flex; flex-direction: column; gap: 24px">'
            '<div style="display: flex; gap: 24px">' + card(*items[0]) + card(*items[1]) + '</div>'
            '<div style="display: flex; gap: 24px">' + card(*items[2]) + card(*items[3]) + '</div></div>\n')


def stats(items, theme, gap=26, h=None):
    """items: (big, label)"""
    txt = '#0F2A22' if theme != 'dark' else '#ffffff'
    big = ACC[theme] if theme != 'mint' else '#14573C'
    out = ''
    for b, label in items:
        out += ('<div style="display: flex; align-items: center; gap: 34px; box-sizing: border-box; padding: 30px 38px; border-radius: 36px; %s">'
                '<div style="flex: none; width: 330px; font-size: %dpx; line-height: 1; font-weight: 800; letter-spacing: -0.03em; color: %s">%s</div>'
                '<div style="flex: 1; font-size: 30px; line-height: 1.3; font-weight: 600; color: %s">%s</div></div>\n'
                ) % (card_bg(theme), 76 if len(b) <= 9 else 62, big, b, txt, label)
    return '<div style="position: relative; display: flex; flex-direction: column; gap: %dpx">' % gap + out + '</div>\n'


def compare(left, right, theme, h=640):
    """left/right: (header, [bullets])"""
    txt = '#0F2A22' if theme != 'dark' else '#ffffff'
    head_bg = '#86D6AB' if theme != 'mint' else '#0F2A22'
    head_fg = '#10251F' if theme != 'mint' else '#86D6AB'

    def col(hd, bullets):
        b = ''.join('<div style="display: flex; gap: 16px; align-items: flex-start"><div style="flex: none; width: 12px; height: 12px; margin-top: 15px; border-radius: 12px; background: %s"></div>'
                    '<div style="font-size: 30px; line-height: 1.3; font-weight: 600; color: %s">%s</div></div>' % (ACC[theme] if theme != 'mint' else '#14573C', txt, t) for t in bullets)
        return ('<div style="flex: 1; box-sizing: border-box; min-height: %dpx; padding: 34px; border-radius: 36px; %s; display: flex; flex-direction: column; gap: 26px">'
                '<div style="align-self: flex-start; padding: 12px 26px; border-radius: 40px; background: %s; color: %s; font-size: 28px; font-weight: 800">%s</div>%s</div>') % (h, card_bg(theme), head_bg, head_fg, hd, b)
    return '<div style="position: relative; display: flex; gap: 24px">' + col(*left) + col(*right) + '</div>\n'


def quiz(qs, theme, start=1):
    out = ''
    for i, q in enumerate(qs):
        last = i == len(qs) - 1
        out += ('<div style="display: flex; align-items: center; gap: 28px; min-height: 120px; box-sizing: border-box; %s">'
                '<div style="flex: none; width: 56px; height: 56px; box-sizing: border-box; border-radius: 16px; border: 4px solid %s"></div>'
                '<div style="flex: 1"><div style="font-size: 24px; font-weight: 800; letter-spacing: 0.14em; color: %s">QUESTION %d</div>'
                '<div style="font-size: 36px; line-height: 1.2; font-weight: 700; color: %s; margin-top: 4px">%s</div></div></div>\n'
                ) % ('' if last else 'border-bottom: 2px dashed %s' % _dash(theme), ACC[theme] if theme != 'mint' else '#0F2A22', ACC[theme] if theme != 'mint' else '#14573C', start + i, INK[theme], q)
    return '<div style="position: relative; display: flex; flex-direction: column">' + out + '</div>\n'


def big_text(lines, theme, size=60):
    t = '<br>'.join(lines)
    return ('<div style="position: relative; font-size: %dpx; line-height: 1.25; font-weight: 700; letter-spacing: -0.01em; color: %s">%s</div>\n' % (size, INK[theme], t))


def callout(theme, text, icon='bulb'):
    circ_bg = '#0F2A22' if theme != 'dark' else '#86D6AB'
    circ_fg = '#86D6AB' if theme != 'dark' else '#10251F'
    txt = '#0F2A22' if theme != 'dark' else '#ffffff'
    return ('<div style="position: relative; display: flex; align-items: center; gap: 28px; box-sizing: border-box; padding: 30px 36px; border-radius: 36px; %s">'
            '<div style="flex: none; width: 76px; height: 76px; border-radius: 76px; background: %s; display: flex; align-items: center; justify-content: center">%s</div>'
            '<div style="flex: 1; font-size: 32px; line-height: 1.3; font-weight: 700; color: %s">%s</div></div>\n') % (card_bg(theme), circ_bg, ico(icon, 40, circ_fg), txt, text)


def text_slide(theme, lines_big, lines_small, n, fname, title, bar=True, size=68, small=44, tag=''):
    """Quiet text slide: logo top, statement in the middle."""
    barhtml = '<div style="width: 120px; height: 8px; border-radius: 8px; background: {{accent}}; margin-bottom: 44px"></div>' if bar else ''
    big = '<div style="font-size: %dpx; line-height: 1.2; font-weight: 800; letter-spacing: -0.02em; color: %s">%s</div>' % (size, INK[theme], '<br>'.join(lines_big))
    sm = ('<div style="margin-top: 36px; font-size: %dpx; line-height: 1.35; font-weight: 600; color: rgba(%s,0.82)">%s</div>' % (small, RGB[theme], '<br>'.join(lines_small))) if lines_small else ''
    mid = '<div style="position: relative; display: flex; flex-direction: column; align-items: flex-start">' + barhtml + big + sm + '</div>\n'
    body = logo(theme) + mid + bottom(theme, n, tag)
    page(theme, title, body, fname)


# ---------------------------------------------------------------- CTA
ICO3 = {'globe': 'globe', 'mail': 'mail', 'phone': 'phone'}


def contact(theme, name, text):
    bd = 'rgba(134,214,171,0.6)' if theme == 'dark' else 'rgba(16,37,31,0.35)'
    bg = 'rgba(6,40,33,0.55)' if theme == 'dark' else 'rgba(255,255,255,0.45)'
    fg = '#86D6AB' if theme == 'dark' else '#0F4A33'
    return ('<div style="display: flex; align-items: center; gap: 20px"><div style="width: 52px; height: 52px; border-radius: 52px; box-sizing: border-box; border: 2px solid %s; background: %s; display: flex; align-items: center; justify-content: center">%s</div>'
            '<div style="font-size: 30px; font-weight: 700; color: %s">%s</div></div>') % (bd, bg, ico(name, 28, fg), INK[theme], text)


def pill(theme):
    if theme == 'dark':
        bg, fg, cbg, cfg = '#F6F5EF', '#10251F', '#10251F', '#ffffff'
    else:
        bg, fg, cbg, cfg = '#10251F', '#ffffff', '#86D6AB', '#10251F'
    return ('<div style="display: flex; align-items: center; justify-content: space-between; width: 610px; height: 88px; box-sizing: border-box; padding: 0 14px 0 38px; border-radius: 88px; background: %s">'
            '<div style="font-size: 32px; font-weight: 700; color: %s">Message us on WhatsApp</div>'
            '<div style="width: 60px; height: 60px; border-radius: 60px; background: %s; display: flex; align-items: center; justify-content: center">%s</div></div>') % (bg, fg, cbg, ARROW % cfg)


def save_later(theme):
    return ('<div style="display: flex; align-items: center; gap: 14px"><svg width="22" height="28" viewBox="0 0 22 28" fill="none" stroke="%s" stroke-width="3" stroke-linejoin="round"><path d="M3 3 H19 V25 L11 19 L3 25 Z"/></svg>'
            '<div style="font-size: 24px; font-weight: 700; color: %s">Save for later</div></div>') % (INK[theme], INK[theme])


def contacts(theme):
    return ('<div style="display: flex; flex-direction: column; gap: 14px">' + contact(theme, 'globe', 'fitvoxglobal.com') + contact(theme, 'mail', 'info@fitvoxglobal.com') +
            contact(theme, 'phone', '+971 55 527 8262') + '</div>')


def cta_typo(theme, eyebrow, lines, n, fname, title, size=100, art=''):
    head = ('<div style="position: relative; display: flex; flex-direction: column; gap: 44px">' + topblock(theme, eyebrow, lines, size=size, gap=56) + pill(theme) + contacts(theme) + '</div>\n')
    body = art + head + bottom(theme, n, save_later(theme))
    page(theme, title, body, fname)


def cta_photo_pair(eyebrow, lines, n, fname, title, size=100):
    pair_img = photo('pair', 'position: absolute; left: 0; top: 180px; width: 1080px; height: 1350px; object-fit: cover; display: block',
                     'Two Fitvox Global consultants at a desk with a laptop, ready to help')
    pair_top = '<div style="position: absolute; left: 0; top: 0; width: 1080px; height: 560px; background: linear-gradient(180deg, rgba(8,52,45,1) 0%, rgba(8,52,45,1) 34%, rgba(8,52,45,0) 100%)"></div>\n'
    head = ('<div style="position: relative; display: flex; flex-direction: column; gap: 44px">' + topblock('dark', eyebrow, lines, size=size, gap=56) + pill('dark') + contacts('dark') + '</div>\n')
    body = pair_img + '\n' + pair_top + BOTTOM_FADE + head + bottom('dark', n, save_later('dark'))
    page2('photo', 'photo', title, body, fname)


# ---------------------------------------------------------------- generic content slide
def content(theme, eyebrow, lines, main, n, fname, title, who=None, size=108, tag=True, gap=64):
    """Title block + main element + bottom row (dashes + site tag)."""
    b = badge(who, theme) if who else ''
    body = b + title_block(theme, eyebrow, lines, size=size, gap=gap) + main + bottom(theme, n, sitetag(theme) if tag else '')
    page(theme, title, body, fname)
