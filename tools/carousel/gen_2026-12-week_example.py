import fvlib as f
import fvt as t
NB = '<span style="white-space: nowrap">e-commerce</span>'
S = lambda slug, n: (lambda k: slug + '-s%d.dc.html' % k)

def post(slug, n):
    f.TOTAL = n
    return lambda k: slug + '-s%d.dc.html' % k

# ================= TUE 1 DEC =================
# P04 08:00 corporate tax registration  (dark cover, cream stats, mint steps, pair CTA)
SL = '2026-12-01-p04-corptax'; F = post(SL, 4)
t.cover_typo('dark', 'Corporate tax', ['Do you need', 'to register', 'for tax?'], F(1), 'Fitvox Global – Corporate tax registration (1/4)', size=108,
             art=t.art_icon('dark', 'tax', size=420, right=70, top=170, op=0.30))
t.content('cream', 'Who registers', ['Know your', 'deadline.'], t.stats([('3 months', 'Companies set up on or after 1 Mar 2024 generally register within 3 months of incorporation'),
          ('AED 1M', 'Individuals register when business turnover goes above AED 1 million a year'),
          ('Free zone', 'Free zone companies generally register and file too')], 'cream', size=54), 2, F(2), 'Fitvox Global – Corporate tax (2/4)', who='woman')
t.content('mint', 'Stay on track', ['Three habits.'], t.steps([('Register on EmaraTax', 'The Federal Tax Authority portal.'),
          ('Keep your records', 'Corporate tax records: 7 years.'), ('File and pay on time', 'Within 9 months of your period end.')], 'mint', gap=30)
          + t.callout('mint', 'A missed registration deadline can mean an AED 10,000 penalty.', 'cal'), 3, F(3), 'Fitvox Global – Corporate tax (3/4)', size=108)
t.cta_photo_pair('Let’s talk', ['Tax sorted,', 'stress gone.'], 4, F(4), 'Fitvox Global – Corporate tax (4/4)')

# P05 12:00 social media managed (team photo cover, dark checklist, cream cards, mint CTA)
SL = '2026-12-01-p05-social'; F = post(SL, 4)
t.cover_photo_team('Social media', ['Posting is a', 'full-time job.'], F(1), 'Fitvox Global – Managed social media (1/4)', size=100)
t.content('dark', 'What it can cover', ['What we', 'handle.'], t.checklist(['A clear content plan', 'Posters and carousels', 'A steady posting schedule', 'Captions and hashtags', 'A simple monthly review'], 'dark', note='Scope depends on your package.'), 2, F(2), 'Fitvox Global – Managed social media (2/4)', who='man')
t.content('cream', 'Why it works', ['Why it', 'works.'], t.cards4([('target', 'A clear plan'), ('palette', 'One brand look'), ('cal', 'A steady schedule'), ('chat', 'Real engagement')], 'cream'), 3, F(3), 'Fitvox Global – Managed social media (3/4)', who='woman')
t.cta_typo('mint', 'Let’s talk', ['Let’s handle', 'your posts.'], 4, F(4), 'Fitvox Global – Managed social media (4/4)', art=t.art_rings('mint', cx=900, cy=1060, radii=(200, 330, 470), op=(0.40, 0.28, 0.16)))

# P06 18:00 audit (cream cover, dark stats, mint checklist, cream CTA)
SL = '2026-12-01-p06-audit'; F = post(SL, 4)
t.cover_typo('cream', 'Auditing', ['Be audit-', 'ready all', 'year.'], F(1), 'Fitvox Global – Audit ready (1/4)', size=108,
             art=t.art_icon('cream', 'audit', size=440, right=60, top=150, op=0.22))
t.content('dark', 'Why it matters', ['Audit or', 'not?'], t.stats([('Renewal', 'Some free zone authorities ask for audited accounts when you renew your licence'),
          ('0% rate', 'Qualifying Free Zone Persons need audited financial statements to claim it on qualifying income'),
          ('7 years', 'Keep corporate tax records for 7 years')], 'dark', size=54), 2, F(2), 'Fitvox Global – Audit ready (2/4)')
t.content('mint', 'Get audit-ready', ['Your', 'checklist.'], t.checklist(['Bank statements in order', 'Invoices and receipts saved', 'Contracts filed', 'Bookkeeping up to date', 'Payroll records kept'], 'mint', note='Requirements differ by authority.'), 3, F(3), 'Fitvox Global – Audit ready (3/4)', who='man')
t.cta_typo('cream', 'Let’s talk', ['Be audit-', 'ready.'], 4, F(4), 'Fitvox Global – Audit ready (4/4)', art=t.art_disc('cream', cx=930, cy=1100, r=210, op=0.14))

# ================= WED 2 DEC =================
# N01 08:00 National Day (3 slides, no CTA)
SL = '2026-12-02-n01-national-day'; F = post(SL, 3)
t.cover_typo('mint', 'UAE National Day', ['Happy 55th', 'National Day.'], F(1), 'Fitvox Global – UAE National Day (1/3)', size=108,
             art=t.art_numeral('mint', '55', right=0, top=330, size=760, op=0.16))
t.text_slide('dark', ['55 years of', 'vision and', 'unity.'], ['Proud to help businesses grow in the UAE.'], 2, F(2), 'Fitvox Global – UAE National Day (2/3)', size=92, small=42)
t.text_slide('cream', ['Happy', 'National Day,', 'UAE.'], ['From all of us at Fitvox Global.'], 3, F(3), 'Fitvox Global – UAE National Day (3/3)', size=96, small=40)

# P08 12:00 e-commerce (dark cover, cream compare, mint steps, dark CTA)
SL = '2026-12-02-p08-ecommerce'; F = post(SL, 4)
t.cover_typo('dark', 'E-commerce', ['Selling', 'online in', 'the UAE.'], F(1), 'Fitvox Global – E-commerce licence (1/4)', size=108,
             art=t.art_icon('dark', 'cart', size=420, right=70, top=170, op=0.30))
t.content('cream', 'Choose a route', ['Mainland or', 'free zone?'], t.compare(('Mainland', ['Commercial licence with an '+NB+' activity', 'Issued by the emirate’s economic department', 'Some emirates offer a standalone '+NB+' licence']),
          ('Free zone', ['Specialised '+NB+' licence', 'Issued by the free zone', 'Selling on the mainland may need extra approvals']), 'cream', h=560), 2, F(2), 'Fitvox Global – E-commerce licence (2/4)', who='woman', size=104)
t.content('mint', 'Before you launch', ['Three', 'things first.'], t.steps([('Pick your licence route', 'Mainland or free zone.'), ('Get the approvals', 'E-commerce licences need TDRA approval.'),
          ('Plan your store', 'Payments, delivery and returns.')], 'mint', gap=34, big=True), 3, F(3), 'Fitvox Global – E-commerce licence (3/4)', who='man')
t.cta_typo('dark', 'Let’s talk', ['Ready to sell', 'online?'], 4, F(4), 'Fitvox Global – E-commerce licence (4/4)', art=t.art_rings('dark', cx=900, cy=1060, radii=(200, 330, 470), op=(0.36, 0.24, 0.12)))

# P09 18:00 website / app / both (cream cover, dark compare, mint steps, pair CTA)
SL = '2026-12-02-p09-web-app'; F = post(SL, 4)
t.cover_typo('cream', 'Website or app', ['Website,', 'app, or', 'both?'], F(1), 'Fitvox Global – Website, app or both (1/4)', size=116,
             art=t.art_icon('cream', 'code', size=440, right=60, top=150, op=0.22))
t.content('dark', 'Know the difference', ['Website', 'vs app.'], t.compare(('Website', ['Easy to find on Google', 'Works on any phone or computer', 'A good first step for most businesses']),
          ('App', ['Lives on the customer’s phone', 'Best for repeat use and bookings', 'Takes longer and costs more to build']), 'dark', h=440), 2, F(2), 'Fitvox Global – Website, app or both (2/4)', who='man')
t.content('mint', 'Our simple rule', ['What to', 'build first.'], t.steps([('Start with a website', 'Most customers find you through search.'), ('Add an app later', 'When customers come back often.'),
          ('Do both', 'When repeat use is the heart of the business.')], 'mint', gap=34, big=True), 3, F(3), 'Fitvox Global – Website, app or both (3/4)', who='woman')
t.cta_photo_pair('Let’s talk', ['Let’s build', 'yours.'], 4, F(4), 'Fitvox Global – Website, app or both (4/4)')

# ================= THU 3 DEC =================
# P10 08:00 trademark (dark cover, cream stats, mint steps, mint CTA)
SL = '2026-12-03-p10-trademark'; F = post(SL, 4)
t.cover_typo('dark', 'Trademark', ['Protect', 'your brand', 'name.'], F(1), 'Fitvox Global – Trademark (1/4)', size=108,
             art=t.art_icon('dark', 'shield', size=420, right=70, top=170, op=0.30))
t.content('cream', 'How it works', ['Good for', '10 years.'], t.stats([('10 years', 'Protection runs from the filing date'), ('Renew', 'Renewable in 10-year terms'),
          ('5 years', 'Not using a mark for 5 years in a row can lead to cancellation')], 'cream', size=54), 2, F(2), 'Fitvox Global – Trademark (2/4)', who='woman')
t.content('mint', 'Your first steps', ['Three', 'steps.'], t.steps([('Check the name is free', 'Search before you build the brand.'), ('File online', 'With the Ministry of Economy.'),
          ('Keep using it', 'Use the mark so you keep the protection.')], 'mint', gap=34, big=True), 3, F(3), 'Fitvox Global – Trademark (3/4)', who='man')
t.cta_typo('mint', 'Let’s talk', ['Protect your', 'brand.'], 4, F(4), 'Fitvox Global – Trademark (4/4)', art=t.art_rings('mint', cx=900, cy=1060, radii=(200, 330, 470), op=(0.40, 0.28, 0.16)))

# P11 12:00 document clearing (team cover, dark checklist, cream cards, dark CTA)
SL = '2026-12-03-p11-paperwork'; F = post(SL, 4)
t.cover_photo_team('Document clearing', ['Stuck in', 'paperwork?'], F(1), 'Fitvox Global – Document clearing (1/4)', size=108)
t.content('dark', 'What we can take on', ['Off your', 'plate.'], t.checklist(['Licence applications and renewals', 'Visa and Emirates ID steps', 'Document attestation', 'Government portal submissions', 'Follow-ups and status updates'], 'dark', note='Services vary by authority.'), 2, F(2), 'Fitvox Global – Document clearing (2/4)', who='woman')
t.content('cream', 'Why it helps', ['Less', 'hassle.'], t.cards4([('doc', 'Papers prepared right'), ('clock', 'Less waiting in queues'), ('stamp', 'Clear status updates'), ('shield', 'Deadlines tracked')], 'cream'), 3, F(3), 'Fitvox Global – Document clearing (3/4)', who='man')
t.cta_typo('dark', 'Let’s talk', ['Skip the', 'paperwork.'], 4, F(4), 'Fitvox Global – Document clearing (4/4)', art=t.art_rings('dark', cx=900, cy=1060, radii=(200, 330, 470), op=(0.36, 0.24, 0.12)))

# P12 18:00 Small Business Relief (cream cover with numeral, mint stats, dark checklist, pair CTA)
SL = '2026-12-03-p12-sbr'; F = post(SL, 4)
t.cover_typo('cream', 'Corporate tax', ['Small', 'Business', 'Relief.'], F(1), 'Fitvox Global – Small Business Relief (1/4)', size=108,
             art=t.art_numeral('cream', '2029', right=-10, top=60, size=440, op=0.11))
t.content('mint', 'The key facts', ['Runs to', '2029.'], t.stats([('2029', 'Relief applies to tax periods ending on or before 31 Dec 2029'), ('AED 3M', 'Annual revenue threshold to qualify'),
          ('Conditions', 'Not every business qualifies. Check the rules for yours.')], 'mint', size=54), 2, F(2), 'Fitvox Global – Small Business Relief (2/4)', who='man')
t.content('dark', 'Check first', ['Does it', 'apply?'], t.checklist(['Is your revenue under AED 3 million?', 'Is your tax period covered?', 'Do you meet all the conditions?', 'Are you registered and filing?'], 'dark', note='Eligibility depends on conditions.'), 3, F(3), 'Fitvox Global – Small Business Relief (3/4)', who='woman')
t.cta_photo_pair('Let’s talk', ['Not sure if', 'you qualify?'], 4, F(4), 'Fitvox Global – Small Business Relief (4/4)')

# ================= FRI 4 DEC =================
# P13 08:00 branding (mint cover, dark cards, cream checklist, cream CTA)
SL = '2026-12-04-p13-branding'; F = post(SL, 4)
t.cover_typo('mint', 'Branding', ['Look the', 'part. Sound', 'the part.'], F(1), 'Fitvox Global – Branding (1/4)', size=108,
             art=t.art_icon('mint', 'palette', size=420, right=60, top=170, op=0.28))
t.content('dark', 'Your brand kit', ['Your', 'brand kit.'], t.cards4([('palette', 'Logo and colours'), ('edit', 'Tone of voice'), ('id', 'Cards and documents'), ('globe', 'Website and social')], 'dark'), 2, F(2), 'Fitvox Global – Branding (2/4)', who='woman')
t.content('cream', 'Keep it consistent', ['Works', 'everywhere.'], t.checklist(['One logo, used the same way', 'Two or three brand colours', 'One or two fonts', 'A short tagline', 'A voice that sounds like you'], 'cream'), 3, F(3), 'Fitvox Global – Branding (3/4)', who='man', size=92)
t.cta_typo('cream', 'Let’s talk', ['Build a brand', 'people trust.'], 4, F(4), 'Fitvox Global – Branding (4/4)', size=96, art=t.art_disc('cream', cx=930, cy=1100, r=210, op=0.14))

# P14 12:00 setup in 6 steps (team cover, cream steps, dark steps, mint CTA)
SL = '2026-12-04-p14-six-steps'; F = post(SL, 4)
t.cover_photo_team('Company setup', ['Setup in', '6 steps.'], F(1), 'Fitvox Global – Company setup in 6 steps (1/4)', size=112)
t.content('cream', 'Steps 1 to 3', ['The', 'start.'], t.steps([('Choose your activity', 'What the business will really do.'), ('Pick mainland or free zone', 'Based on where you will trade.'), ('Reserve your trade name', 'Check it is available.')], 'cream', gap=34, big=True), 2, F(2), 'Fitvox Global – Company setup in 6 steps (2/4)', who='woman')
body = t.steps([('Submit your documents', 'And get the approvals.'), ('Receive your licence', 'Your company is official.'), ('Open the bank account', 'Then visas and office.')], 'dark', gap=34, big=True)
f.TOTAL = 4
t.content('dark', 'Steps 4 to 6', ['The', 'finish.'], body.replace('>1<', '>4<').replace('>2<', '>5<').replace('>3<', '>6<'), 3, F(3), 'Fitvox Global – Company setup in 6 steps (3/4)', who='man')
t.cta_typo('mint', 'Let’s talk', ['Start step 1', 'today.'], 4, F(4), 'Fitvox Global – Company setup in 6 steps (4/4)', art=t.art_rings('mint', cx=900, cy=1060, radii=(200, 330, 470), op=(0.40, 0.28, 0.16)))

# P15 18:00 quiz (mint cover, cream quiz, dark quiz, pair CTA)
SL = '2026-12-04-p15-quiz'; F = post(SL, 4)
t.cover_typo('mint', 'Quick quiz', ['Ready to', 'launch?'], F(1), 'Fitvox Global – Ready to launch quiz (1/4)', size=124,
             art=t.art_numeral('mint', '?', right=60, top=250, size=760, op=0.16))
t.content('cream', 'Questions 1 to 4', ['Yes or', 'not yet?'], t.quiz(['Do you know your business activity?', 'Have you picked mainland or free zone?', 'Is your trade name idea checked?', 'Do you have a budget range in mind?'], 'cream'), 2, F(2), 'Fitvox Global – Ready to launch quiz (2/4)', who='woman')
t.content('dark', 'Questions 5 to 8', ['Keep', 'going.'], t.quiz(['Are your documents ready?', 'Do you know how many visas you need?', 'Have you planned your bank account?', 'Do you know your tax duties?'], 'dark', start=5), 3, F(3), 'Fitvox Global – Ready to launch quiz (3/4)', who='man')
t.cta_photo_pair('Let’s talk', ['Mostly “not yet”?', 'We can help.'], 4, F(4), 'Fitvox Global – Ready to launch quiz (4/4)', size=92)

# ================= SAT 5 DEC =================
# P16 08:00 first 90 days of marketing (dark cover, cream steps, mint checklist, dark CTA)
SL = '2026-12-05-p16-90days'; F = post(SL, 4)
t.cover_typo('dark', 'Marketing', ['Your first', '90 days.'], F(1), 'Fitvox Global – First 90 days of marketing (1/4)', size=124,
             art=t.art_numeral('dark', '90', right=10, top=330, size=620, op=0.15))
t.content('cream', 'A simple plan', ['Three', 'phases.'], t.steps([('Days 1 to 30', 'Brand, website and social profiles.'), ('Days 31 to 60', 'Post steadily and test what works.'), ('Days 61 to 90', 'Review results and do more of what works.')], 'cream', gap=34, big=True), 2, F(2), 'Fitvox Global – First 90 days of marketing (2/4)', who='man')
t.content('mint', 'Keep it simple', ['Less is', 'more.'], t.checklist(['One clear offer', 'One main channel first', 'A posting schedule', 'Track every enquiry'], 'mint', note='Add more once the basics work.'), 3, F(3), 'Fitvox Global – First 90 days of marketing (3/4)', who='woman')
t.cta_typo('dark', 'Let’s talk', ['Plan your', 'first 90 days.'], 4, F(4), 'Fitvox Global – First 90 days of marketing (4/4)', art=t.art_rings('dark', cx=900, cy=1060, radii=(200, 330, 470), op=(0.36, 0.24, 0.12)))

# P17 12:00 4 questions mainland or free zone (cream cover numeral 4, dark steps, mint compare, pair CTA)
SL = '2026-12-05-p17-four-questions'; F = post(SL, 4)
t.cover_typo('cream', 'Mainland or free zone', ['4 questions', 'before you', 'choose.'], F(1), 'Fitvox Global – 4 questions before you choose (1/4)', size=108,
             art=t.art_numeral('cream', '4', right=40, top=300, size=760, op=0.13))
t.content('dark', 'Four questions', ['Ask', 'yourself.'], t.steps([('Who are your customers?', 'Inside the UAE or abroad?'), ('Do you need a physical office?', 'Rules differ by authority.'), ('How many visas?', 'Quotas vary by licence.'), ('What is your activity?', 'Some are limited to certain zones.')], 'dark', gap=26), 2, F(2), 'Fitvox Global – 4 questions before you choose (2/4)', who='woman')
t.content('mint', 'Often chosen when', ['Common', 'fits.'], t.compare(('Mainland', ['Trading with customers across the UAE', 'Choosing your own premises', 'Some activities need a mainland licence']),
          ('Free zone', ['A simple, package-style setup', 'Working with international clients', 'Selling onshore may need extra approvals']), 'mint', h=520), 3, F(3), 'Fitvox Global – 4 questions before you choose (3/4)', who='man')
t.cta_photo_pair('Let’s talk', ['Let us help you', 'decide.'], 4, F(4), 'Fitvox Global – 4 questions before you choose (4/4)', size=96)

# P18 18:00 before you message us (team cover, cream checklist, mint steps, cream CTA)
SL = '2026-12-05-p18-before-message'; F = post(SL, 4)
t.cover_photo_team('Getting started', ['Before you', 'message us.'], F(1), 'Fitvox Global – Before you message us (1/4)', size=108)
t.content('cream', 'Have these ready', ['Your', 'checklist.'], t.checklist(['Passport copies of the shareholders', 'Your business activity idea', 'Two or three trade name ideas', 'How many visas you need', 'Your budget range'], 'cream', note='Not everything? Message us anyway.'), 2, F(2), 'Fitvox Global – Before you message us (2/4)', who='man')
t.content('mint', 'What happens next', ['Three', 'steps.'], t.steps([('You send a message', 'WhatsApp or email.'), ('We suggest the best route', 'Based on your activity and goals.'), ('We guide you step by step', 'From licence to bank account.')], 'mint', gap=34, big=True), 3, F(3), 'Fitvox Global – Before you message us (3/4)', who='woman')
t.cta_typo('cream', 'Let’s talk', ['Ready when', 'you are.'], 4, F(4), 'Fitvox Global – Before you message us (4/4)', art=t.art_disc('cream', cx=930, cy=1100, r=210, op=0.14))
print('done')
