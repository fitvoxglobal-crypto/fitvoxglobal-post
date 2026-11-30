import fvlib as f
import fvt as t

# ================= Tribute (3 slides, text only) =================
SL = '2026-11-30-p00-tribute'
t.set_total(3)
t.cover_typo('dark', 'Commemoration Day', ['We', 'remember.'], SL + '-s1.dc.html', 'Fitvox Global – Commemoration Day (1/3)', size=124,
             art=t.art_rings('dark', cx=900, cy=1020, radii=(200, 330, 470), op=(0.30, 0.20, 0.10)))
t.text_slide('dark', ['Every year on 30 November,', 'the UAE honours its', 'fallen heroes.'], ['At 11:30, the country pauses', 'for a minute of silence.'], 2,
             SL + '-s2.dc.html', 'Fitvox Global – Commemoration Day (2/3)', size=66, small=42)
t.text_slide('dark', ['With respect', 'and gratitude.'], ['From all of us at Fitvox Global.'], 3,
             SL + '-s3.dc.html', 'Fitvox Global – Commemoration Day (3/3)', size=96, small=40)

# ================= P03: 5 mistakes (4 slides) =================
SL = '2026-11-30-p03-mistakes'
t.set_total(4)
t.cover_typo('cream', 'Start smart', ['5 mistakes', 'new founders', 'make.'], SL + '-s1.dc.html', 'Fitvox Global – 5 mistakes new founders make (1/4)', size=108,
             art=t.art_numeral('cream', '5', right=10, top=210, size=880, op=0.13))
main = t.steps([('Choosing the activity by price only', 'Pick the one that matches what you really do.'),
                ('Leaving the bank account for last', 'Start the file early. Banks look closely.'),
                ('Missing tax registration', 'Companies generally have 3 months from incorporation. A missed deadline can mean AED 10,000.')], 'mint', gap=30)
t.content('mint', 'Start smart', ['Mistakes', '1 to 3.'], main, 2, SL + '-s2.dc.html', 'Fitvox Global – 5 mistakes (2/4)', who='man')
main = t.steps([('Mixing personal and business money', 'Keep a separate account for the company.'),
                ('Not keeping records', 'Keep tax records for at least 7 years after each tax period.')], 'dark', gap=34) + t.callout('dark', 'Good habits start in month one.')
t.content('dark', 'Start smart', ['Mistakes', '4 and 5.'], main, 3, SL + '-s3.dc.html', 'Fitvox Global – 5 mistakes (3/4)', who='woman')
t.cta_photo_pair('Let’s talk', ['Avoid all five', 'with us.'], 4, SL + '-s4.dc.html', 'Fitvox Global – 5 mistakes (4/4)')
print('done')
