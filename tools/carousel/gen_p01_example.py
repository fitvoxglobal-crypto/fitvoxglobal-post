import fvlib as f
from fvlib import *

f.TOTAL = 4
PH['p01'] = ('1ae1e6108674071117a77809f32c72e1', 'photos/scene-p01-bank-documents.jpg')
SLUG = '2026-11-29-p01-bank'

# ---- S1 cover (photo) ----
cover_img = photo('p01', 'position: absolute; left: 0; top: 0; width: 1080px; height: 1350px; object-fit: cover; display: block',
                  'Three Fitvox Global consultants reviewing company documents at a desk in a Dubai office')
cover_top = '<div style="position: absolute; left: 0; top: 0; width: 1080px; height: 620px; background: linear-gradient(180deg, rgba(5,38,30,0.5) 0%, rgba(5,38,30,0) 100%)"></div>\n'
body = cover_img + '\n' + cover_top + BOTTOM_FADE + topblock('dark', 'Banking', ['Licence done.', 'Now the bank.'], size=100, gap=64) + bottom('dark', 1, swipe('dark'))
page2('photo', 'photo', 'Fitvox Global carousel – Bank account opening (1/4)', body, SLUG + '-s1.dc.html')

# ---- S2 cream: checklist with woman badge ----
def check_row(label, last=False):
    return ('<div style="display: flex; align-items: center; gap: 28px; height: 104px; box-sizing: border-box; %s">'
            '<div style="width: 52px; height: 52px; border-radius: 52px; background: #86D6AB; display: flex; align-items: center; justify-content: center">'
            '<svg width="26" height="20" viewBox="0 0 26 20" fill="none" stroke="#10251F" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10 L10 17 L23 3"/></svg></div>'
            '<div style="font-size: 38px; font-weight: 700; color: #10251F">%s</div></div>\n') % ('' if last else 'border-bottom: 2px dashed rgba(16,37,31,0.2)', label)
labels = ['Trade licence', 'Company documents (MOA/AOA)', 'Owner and signatory passports', 'Emirates ID and visa, if resident', 'Proof of address']
rows = ''.join(check_row(l, i == 4) for i, l in enumerate(labels))
note = '<div style="margin-top: 22px; font-size: 26px; font-weight: 600; color: rgba(16,37,31,0.62)">Requirements differ by bank.</div>'
body = photo_medallion('woman', '{{accent}}', 1.3, 0.49, 0.30, 'Fitvox Global consultant smiling') + topblock('cream', 'Bank checklist', ['What banks', 'ask for.'], gap=64) + \
       '<div style="position: relative; display: flex; flex-direction: column">' + rows + note + '</div>\n' + bottom('cream', 2, sitetag('cream'))
page('cream', 'Fitvox Global carousel – Bank account opening (2/4)', body, SLUG + '-s2.dc.html')

# ---- S3 mint: 2x2 cards with man badge ----
ICONS = {
 'doc': '<path d="M12 5 H25 L31 11 V35 H12 Z"/><path d="M25 5 V11 H31"/><path d="M17 20 H26 M17 26 H26"/>',
 'diff': '<path d="M9 15 H31 M9 25 H31"/><path d="M24 8 L16 32"/>',
 'ask': '<circle cx="20" cy="20" r="14"/><path d="M15.5 16 Q15.5 11.5 20 11.5 Q24.5 11.5 24.5 16 Q24.5 19 20 21 V23.5"/><path d="M20 28.5 V29"/>',
 'clock': '<circle cx="20" cy="20" r="14"/><path d="M20 11 V20 L27 24"/>',
}
def card(icon, label):
    return ('<div style="flex: 1; box-sizing: border-box; height: 262px; padding: 34px; border-radius: 36px; background: rgba(248,246,240,0.94); display: flex; flex-direction: column; justify-content: space-between">'
            '<div style="width: 76px; height: 76px; border-radius: 76px; background: #0F2A22; display: flex; align-items: center; justify-content: center">'
            '<svg width="40" height="40" viewBox="0 0 40 40" fill="none" stroke="#86D6AB" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">%s</svg></div>'
            '<div style="font-size: 34px; line-height: 1.2; font-weight: 700; color: #0F2A22">%s</div></div>') % (ICONS[icon], label)
grid = ('<div style="position: relative; display: flex; flex-direction: column; gap: 24px">'
        '<div style="display: flex; gap: 24px">' + card('doc', 'Missing papers') + card('diff', 'Details that don’t match') + '</div>'
        '<div style="display: flex; gap: 24px">' + card('ask', 'Unclear business activity') + card('clock', 'Leaving it late') + '</div></div>\n')
body = photo_medallion('man', '#0F2A22', 1.25, 0.51, 0.33, 'Fitvox Global business advisor smiling') + topblock('mint', 'Common delays', ['What slows', 'it down.'], gap=64) + grid + bottom('mint', 3, sitetag('mint'))
page('mint', 'Fitvox Global carousel – Bank account opening (3/4)', body, SLUG + '-s3.dc.html')

# ---- S4 CTA dark with pair photo ----
ICO = {
 'globe': '<circle cx="20" cy="20" r="13"/><path d="M7 20 H33"/><ellipse cx="20" cy="20" rx="6" ry="13"/>',
 'mail': '<rect x="7" y="11" width="26" height="18" rx="3"/><path d="M7 14 L20 24 L33 14"/>',
 'phone': '<path d="M12 8 Q9 8 9.5 12.5 Q11 26 27.5 30.5 Q32 31 32 28 L32 25 L26 23 L24 26 Q18 23 15 17 L17 15 L15 9 Z"/>',
}
def contact(icon, text):
    return ('<div style="display: flex; align-items: center; gap: 20px"><div style="width: 52px; height: 52px; border-radius: 52px; box-sizing: border-box; border: 2px solid rgba(134,214,171,0.6); background: rgba(6,40,33,0.55); display: flex; align-items: center; justify-content: center">'
            '<svg width="28" height="28" viewBox="0 0 40 40" fill="none" stroke="#86D6AB" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">%s</svg></div>'
            '<div style="font-size: 30px; font-weight: 700; color: #ffffff">%s</div></div>') % (ICO[icon], text)
pill = ('<div style="display: flex; align-items: center; justify-content: space-between; width: 610px; height: 88px; box-sizing: border-box; padding: 0 14px 0 38px; border-radius: 88px; background: #F6F5EF">'
        '<div style="font-size: 32px; font-weight: 700; color: #10251F">Message us on WhatsApp</div>'
        '<div style="width: 60px; height: 60px; border-radius: 60px; background: #10251F; display: flex; align-items: center; justify-content: center">' + (ARROW % '#ffffff') + '</div></div>')
contacts = '<div style="display: flex; flex-direction: column; gap: 14px">' + contact('globe', 'fitvoxglobal.com') + contact('mail', 'info@fitvoxglobal.com') + contact('phone', '+971 55 527 8262') + '</div>'
save = ('<div style="display: flex; align-items: center; gap: 14px"><svg width="22" height="28" viewBox="0 0 22 28" fill="none" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><path d="M3 3 H19 V25 L11 19 L3 25 Z"/></svg>'
        '<div style="font-size: 24px; font-weight: 700; color: #ffffff">Save for later</div></div>')
pair_img = photo('pair', 'position: absolute; left: 0; top: 180px; width: 1080px; height: 1350px; object-fit: cover; display: block',
                 'Two Fitvox Global consultants at a desk with a laptop, ready to help')
pair_top = '<div style="position: absolute; left: 0; top: 0; width: 1080px; height: 560px; background: linear-gradient(180deg, rgba(8,52,45,1) 0%, rgba(8,52,45,1) 34%, rgba(8,52,45,0) 100%)"></div>\n'
head = '<div style="position: relative; display: flex; flex-direction: column; gap: 44px">' + topblock('dark', 'Ready to apply?', ['Get your file', 'bank-ready.'], size=100, gap=56) + pill + contacts + '</div>\n'
body = pair_img + '\n' + pair_top + BOTTOM_FADE + head + bottom('dark', 4, save)
page2('photo', 'photo', 'Fitvox Global carousel – Bank account opening (4/4)', body, SLUG + '-s4.dc.html')
print('written')
