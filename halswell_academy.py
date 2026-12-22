"""The Proteus Sports Group x Halswell United AFC Academy 2027 page.

Content comes from the Academy 2027 prospectus. The page takes expressions of interest only:
registration and payment are handled by Halswell United through 360Player once a place is offered.
"""
from icons import icon

ROUTE = '/halswell-academy/'
TITLE = 'Proteus Football Academy 2027'
DESCRIPTION = 'The Proteus Football Academy 2027, in partnership with Halswell United AFC: a 33-week football development programme for boys and girls across Christchurch. Express your interest.'

FACTS = [('33', 'weeks', 'Across Terms 1–4'), ('7', 'Academy teams', 'Boys and girls'), ('2', 'sessions a week', 'One turf, one grass'), ('3', 'development plans', 'Per player, per year')]

PRINCIPLES = [
    ('Training first', 'Around 80% of the Academy experience is training. It is about longer-term development and commitment, not weekend results.'),
    ('The club caters for the games', 'Halswell United provides the fixtures, the teams and match-day football.'),
    ('Club + Academy = the pathway', 'Together we connect Academy training to club teams and senior football.'),
]

STANDARD = [
    'OFC C Licence minimum, OFC B Licence preferred',
    'First Aid trained and qualified',
    'Police vetted, inducted and Child Protection Policy signed',
    'Purposeful session planning aligned to one methodology',
    'Qualified Coach, Assistant Coach and GK Coach support for every team',
    'Ongoing coach education through the Proteus network',
    'Clear player-to-coach ratios and individual attention',
]

WITHOUT_BALL = ['Compact, connected structure', 'Defend under the ball', 'Pressure fast and in numbers', 'Plan › Press › Punish', 'Win it and remove the threat']
WITH_BALL = ['Use width and depth', 'Maintain close connections', 'Create triangles and passing lines', 'Be unpredictable in attack', 'Patient › Probe › Penetrate']

THREE_C = [
    ('Cognition', 'Perception, conception, decision, execution, assessment'),
    ('Competence', 'Ball control, movement, position play, principles of play, system of play'),
    ('Character', 'Positive, respectful, ambitious, dedicated, reflective, resilient. Healthy habits: sleep, study, nutrition'),
]

TEAMS = ['U13 Boys', 'U14 Boys', 'U15 Boys', 'U17 Boys', 'U13 Girls', 'U15 Girls', 'U17 Girls']

STEPS = [
    ('Offers emailed', 'Places are offered first to players already known to the Academy team, who can accept or decline. Players the Academy team believes are ready can be offered a place now.'),
    ('Accept and pay your $500 deposit', 'This secures your place, and the balance is paid weekly.'),
    ('Remaining places announced', 'After offers close, we announce the places that are left. These are trialled over February.'),
    ('Register through 360Player', 'Registration, the deposit and weekly payments are completed through 360Player. Payment dates are confirmed in your offer.'),
    ('Induction and development', 'Join the programme, receive your kit and connect with your coaches.'),
]

FEE_SPLIT = [  # (label, percent, slice colour, label colour on the slice)
    ('Academy Director', 20.10, '#d8f63a', '#2a1149'),
    ('Team head coaches', 15.65, '#e7f7a6', '#2a1149'),
    ('Training surfaces and wet-weather options', 6.45, '#a24de8', '#2a1149'),
    ('Dynasty kit: T-shirt and shorts', 6.00, '#dcc4f8', '#2a1149'),
    ('Halswell United winter registration', 9.75, '#5a2793', '#ffffff'),
    ('Administration and marketing', 2.25, '#9a64d6', '#ffffff'),
    ('Workshops: S&C, nutrition and mental skills', 1.35, '#c3a0ee', '#2a1149'),
    ('Insurance', 1.10, '#7438b8', '#ffffff'),
    ('Academy Day', 0.20, '#a66ae6', '#ffffff'),
    ('Team equipment, video analysis, 360Player and programme delivery', 37.15, '#dbbcfb', '#2a1149'),
]


DEV_PROGRAMME = [
    'Train with our Academy coaching staff',
    'Individual development within a high performance environment',
    'Flexible training arrangements to suit your schedule',
    'Continue playing for your current club or team',
]


def fee_donut():
    """The fee breakdown as an SVG ring: large slices labelled inside, small ones by leader lines."""
    import math
    cx, cy, ro, ri = 430, 340, 300, 112
    pt = lambda r, a: (cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a)))
    parts, labels, small, at = [], [], [], 0.0
    for name, v, colour, ink in FEE_SPLIT:
        a0, a1 = at * 3.6, (at + v) * 3.6
        large = 1 if a1 - a0 > 180 else 0
        (x0, y0), (x1, y1) = pt(ro, a0), pt(ro, a1)
        (x2, y2), (x3, y3) = pt(ri, a1), pt(ri, a0)
        parts.append(f'<path d="M{x0:.1f} {y0:.1f}A{ro} {ro} 0 {large} 1 {x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}A{ri} {ri} 0 {large} 0 {x3:.1f} {y3:.1f}Z" fill="{colour}"/>')
        mid = (a0 + a1) / 2
        if v >= 5:
            narrow = v < 12
            lx, ly = pt(244 if narrow else (ro + ri) / 2 + (18 if v > 30 else 6), mid)
            labels.append(f'<text x="{lx:.1f}" y="{ly + (10 if narrow else 12):.1f}" text-anchor="middle" fill="{ink}" class="hal-donut-big{" hal-donut-mid" if narrow else ""}">{v:.2f}%</text>')
        else:
            small.append((mid, v))
        at += v
    # small slices: stacked labels to the left, highest slice angle first
    for k, (mid, v) in enumerate(sorted(small, key=lambda t: -t[0])):
        px, py = pt(ro + 2, mid)
        ty = cy + 128 + k * 48
        tx = cx - 330
        labels.append(f'<polyline points="{tx + 8},{ty - 7} {tx + 40},{ty - 7} {px:.1f},{py:.1f}" fill="none" stroke="#d9c7f2" stroke-width="1.6"/><text x="{tx}" y="{ty}" text-anchor="end" class="hal-donut-small">{v:.2f}%</text>')
    summary = '; '.join(f'{n} {v:.2f}%' for n, v, _, _ in FEE_SPLIT)
    return (f'<svg class="hal-donut-svg" viewBox="40 0 720 690" role="img" aria-label="Where your programme fee goes: {summary}">'
            f'<circle cx="{cx}" cy="{cy}" r="{ro + 3}" fill="none" stroke="#f1e6ff" stroke-width="5" class="hal-donut-ring"/>'
            f'<g stroke="#f4ecff" stroke-width="2" stroke-linejoin="round">{"".join(parts)}</g>'
            f'<circle cx="{cx}" cy="{cy}" r="{ri}" fill="#1f0b3a" stroke="#f4ecff" stroke-width="2"/>'
            f'<text x="{cx}" y="{cy + 8}" text-anchor="middle" class="hal-donut-centre">100%</text>'
            f'<text x="{cx}" y="{cy + 44}" text-anchor="middle" class="hal-donut-caption">OF YOUR PROGRAMME</text>'
            f'<text x="{cx}" y="{cy + 66}" text-anchor="middle" class="hal-donut-caption">FEE</text>'
            f'{"".join(labels)}</svg>')

VALUE = [
    ('award', 'UEFA B Licence Academy Director'),
    ('users', 'Qualified coach, assistant and goalkeeper coach for every team'),
    ('pitch', 'Turf training every week'),
    ('shirt', 'Dynasty training T-shirt and shorts'),
    ('video', 'HUDL video review'),
    ('clipboard', 'Three Individual Development Plans a year'),
    ('pulse', 'S&C, nutrition and mental-skills workshops'),
    ('phone', '360Player app'),
]

ALSO_INCLUDED = [
    'Additional international coaching support',
    'New team playing equipment',
    'Academy Days and a combined session each fortnight',
    'The highest appropriate competition possible',
]

TOURNAMENTS = [
    ('Christchurch · July', 'Christchurch International Cup', 'U13–U15'),
    ('Cambridge · October', 'Weir Rose Bowl', 'U14 boys · U13/U15 girls'),
    ('South Island · Sep/Oct', 'South Island Junior Championships', 'U13–U17'),
    ('Auckland · December', 'Western Springs U17 Tournament', 'U17 boys and girls'),
    ('Gold Coast · Sep/Oct', 'Premier Invitational', 'U13–U17'),
    ('Sydney · October', 'Sydney International Cup', 'U13–U16'),
]

PARTNERS = ['Ricki Herbert Football Academy', 'Christchurch United', 'Preston North End FC', 'Performance ACT', 'Conrad Goodhew Nutrition', 'HUDL', '360Player']

GLANCE = [
    ('WHO IT’S FOR', 'Boys and girls from U13 to U17, from Halswell United and from clubs and schools across Christchurch.'),
    ('WHAT IT IS', 'A 33-week football development programme in 2027: two sessions a week with specialist coaches, individual development plans and a pathway to senior football.'),
    ('HOW IT WORKS', 'Train in the Academy and play your games for Halswell United. Express your interest below and our team will be in touch with the next steps.'),
]

GPS = [
    ('Track performance', 'Speed, distance, sprints and physical output.'),
    ('Measure progress', 'Monitor personal bests and improvements over time.'),
    ('Train smarter', 'Track workload and recovery to help manage fatigue.'),
    ('Stay motivated', 'Compete through leaderboards and performance feedback.'),
]

FAQ = [
    ('Do I need to be a Halswell United member to apply?', 'No. The Academy is open to the best players across Christchurch. Club membership is not a prerequisite to being considered for the training environment.'),
    ('What if I only want to train, not play for Halswell United?', 'Players from outside Halswell United have different opportunities to train in the Academy, and these are confirmed individually with each family. No separate training-only fee is published.'),
    ('How do I secure a place?', 'Start by expressing your interest below. Places are offered by the Academy team. When you accept an offer, you pay your $500 deposit and complete registration through 360Player.'),
    ('Is GPS tracking included in the fee?', 'No. Titan GPS units are optional. Players can purchase them through the Academy at an additional cost, and the data works alongside our HUDL camera technology.'),
    ('Is there a family discount or hardship support?', 'Yes, ask us. Families with more than one player in the Academy can ask about a family discount, and families who find the fee difficult can ask about financial hardship support. Email oliver@proteus.nz or use the links in the Places and fees section.'),
    ('What does the fee include?', 'The 33-week programme and the inclusions listed on this page, including a Dynasty training T-shirt and shorts. Halswell United registration is paid separately to the club.'),
    ('How is the fee paid?', 'A $500 deposit secures your place when you accept your offer. The balance is paid weekly: $34.89 a week over the 33-week programme. The total programme fee is $1,651.40 incl. GST ($1,436 + GST), the same for every player, U13 to U17, boys and girls.'),
    ('I was in the Academy last year. Do I need new kit?', 'Not if you still have last year’s Academy training top and shorts. Choose the no-apparel option when you register: $31.25 a week, $1,531.40 incl. GST in total. If you don’t have them, you purchase them with the standard fee.'),
    ('Are tournaments included?', 'No. Tournaments are optional and costed separately. Entries are not guaranteed, and costs are shared before you commit.'),
    ('Can my child move between age groups?', 'Yes. The Academy Director reviews movement between groups each term, and players are placed by development need, not simply age.'),
    ('Is a scholarship or First Team place guaranteed?', 'No. Selection is earned through development, attitude and performance. Academy membership does not guarantee First Team selection, scholarships or overseas placement.'),
]


def ticks(items, esc, check):
    return ''.join(f'<li>{check}{esc(x)}</li>' for x in items)


def faq_html(esc):
    return '<div class="faq-list">' + ''.join(f'<details><summary>{esc(q)} <span aria-hidden="true">+</span></summary><p>{esc(a)}</p></details>' for q, a in FAQ) + '</div>'


def _field(fid, label, req=False, kind='text', extra='', attrs='', ph='', opts=None):
    tag = f'<span>({"required" if req else "optional"})</span>'
    r = ' required' if req else ''
    if opts is not None:
        body = f'<select id="{fid}"{r} data-extra="{extra}"><option value="">{ph or "Choose"}</option>' + ''.join(f'<option>{o}</option>' for o in opts) + '</select>'
    else:
        name = ' name="name" autocomplete="name"' if fid.endswith('-name') else (' name="email" autocomplete="email"' if kind == 'email' else '')
        data = f' data-extra="{extra}"' if extra else ''
        body = f'<input id="{fid}" type="{kind}"{name}{r}{data} maxlength="200" placeholder="{ph}" {attrs}>'
    return f'<div class="field"><label for="{fid}">{label} {tag}</label>{body}</div>'


def panel(esc, arrow, sends, key_attr, pid, interest, heading, lead, rows, hidden=False, message=True, labels=''):
    button = 'Send expression of interest' if sends else 'Prepare expression of interest'
    note = 'We only use your details to reply about the Academy.' if sends else 'Your message is only sent when you send the email from your email app.'
    message_html = f'<div class="field"><label for="hal-{pid}-message">Anything else we should know? <span>(optional)</span></label><textarea id="hal-{pid}-message" name="message" rows="4" maxlength="3000" placeholder="Playing experience, goals or any questions."></textarea></div>' if message else ''
    rows_html = ''.join(f'<div class="form-row">{r}</div>' if isinstance(r, str) and r.startswith('<div class="field">') and r.count('class="field"') > 1 else r for r in rows)
    return f'''<div class="enquiry-panel hal-form" role="tabpanel" id="hal-panel-{pid}" aria-labelledby="hal-tab-{pid}"{' hidden' if hidden else ''}><h3>{heading}</h3><p>{lead}</p><noscript><p>Please email <a href="mailto:oliver@proteus.nz">oliver@proteus.nz</a>. The form needs JavaScript.</p></noscript><form data-enquiry data-recipient="oliver@proteus.nz" data-sheet-tab="{heading}" {labels or ' data-name-label="Parent or guardian"'} action="mailto:oliver@proteus.nz" method="post" enctype="text/plain"{key_attr}><input class="form-trap" type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true"><input type="hidden" name="interest" value="{interest}">{rows_html}{message_html}<button class="button button-primary" type="submit"><span data-submit-text>{button}</span> {arrow}</button><p class="form-note">{note}</p><p class="form-status" data-role="status" role="status" aria-live="polite"></p></form><div class="enquiry-sent" data-role="sent" hidden><p class="eyebrow">THANK YOU</p><h3 tabindex="-1">We’ve got your expression of interest.</h3><p>Our team will reply to the email address you gave us with the next steps. For anything urgent, email <a href="mailto:oliver@proteus.nz">oliver@proteus.nz</a>.</p></div><div class="enquiry-preview" data-role="preview" hidden><p class="eyebrow">YOUR DETAILS ARE READY TO REVIEW</p><h3>One more step: send your email.</h3><p class="form-note" data-role="fallback-note" hidden>We couldn’t send your message automatically, so we’ve prepared it as an email instead.</p><label for="hal-{pid}-summary">Your prepared message</label><textarea id="hal-{pid}-summary" data-role="summary" rows="9" readonly></textarea><div class="button-row"><a class="button button-primary" data-role="email" href="mailto:oliver@proteus.nz">Open email draft {arrow}</a><button class="button button-secondary" data-role="copy" type="button">Copy message</button></div><p data-role="copy-status" role="status" aria-live="polite"></p></div></div>'''


def _player_rows(pid, team_hint):
    # Matches the columns of the Academy 'Form_Responses' sheets (and Oliver's Google Forms).
    return [_field(f'hal-{pid}-name', 'Full player name', True, ph='First and last name') + _field(f'hal-{pid}-dob', 'Date of birth', True, 'date', 'DOB'),
            _field(f'hal-{pid}-email', 'Primary email address', True, 'email', ph='you@example.com') + _field(f'hal-{pid}-phone', 'Primary cell phone number', True, 'tel', 'Primary Cell Phone Number', 'autocomplete="tel"', '021 000 0000'),
            _field(f'hal-{pid}-team', '2026 seasonal team', True, extra='2026 seasonal team', ph=team_hint) + _field(f'hal-{pid}-position', 'Preferred position(s)', True, extra='Preferred Position(s)', ph='e.g. centre back, winger')]


def forms_html(esc, arrow, sends, key_attr, outside_attr=None):
    team_opts = TEAMS + ['Not sure yet']
    club = panel(esc, arrow, sends, key_attr, 'club', 'Proteus Football Academy 2027 — Halswell United player',
        'Halswell United players',
        'For players who are at Halswell United now, or who plan to play for the club in 2027. Complete the short form below and our Academy team will be in touch about the programme and a place in the Academy.',
        _player_rows('club', 'e.g. Halswell U14 Div 1'),
        message=False, labels=' data-name-label="Full Player Name" data-email-label="Primary Email address"')
    outside = panel(esc, arrow, sends, key_attr if outside_attr is None else outside_attr, 'outside', 'Proteus Football Academy 2027 — Outside Halswell United',
        'Players from outside Halswell United',
        'Open to players from other clubs and schools across Christchurch. Complete the short form below and our Academy team will be in touch about the programme and a place in the Academy.',
        _player_rows('outside', 'Club or school and team, e.g. Cashmere Tech U14'),
        hidden=True, message=False, labels=' data-name-label="Full Player Name" data-email-label="Primary Email address"')
    tabs = '<div class="hal-tabs" role="tablist" aria-label="Which describes the player?" data-tabs><button type="button" role="tab" id="hal-tab-club" aria-controls="hal-panel-club" aria-selected="true">Halswell United player</button><button type="button" role="tab" id="hal-tab-outside" aria-controls="hal-panel-outside" aria-selected="false" tabindex="-1">Outside Halswell United</button></div>'
    return f'<div class="hal-forms">{tabs}{club}{outside}</div>'


def page(image, button, esc, arrow, check, sends, key_attr, back, outside_attr=None):
    facts = ''.join(f'<div><strong>{n}</strong><span>{esc(a)}</span><em>{esc(b)}</em></div>' for n, a, b in FACTS)
    principles = ''.join(f'<article><span>0{i}</span><h3>{esc(t)}</h3><p>{esc(x)}</p></article>' for i, (t, x) in enumerate(PRINCIPLES, 1))
    three_c = ''.join(f'<article><span>0{i}</span><h3>{esc(t)}</h3><p>{esc(x)}</p></article>' for i, (t, x) in enumerate(THREE_C, 1))
    teams = ''.join(f'<li><strong>{esc(t)}</strong><span>{"Boys’" if "Boys" in t else "Girls’"} Academy squad</span></li>' for t in TEAMS) + f'<li class="hal-team-cta"><strong>Not sure which team?</strong><span>Tell us about the player and we’ll point you to the right group.</span><a class="text-link" href="#interest">Express your interest {arrow}</a></li>'
    steps = ''.join(f'<li><span>{i:02d}</span><div><h3>{esc(t)}</h3><p>{esc(x)}</p></div></li>' for i, (t, x) in enumerate(STEPS, 1))
    tournaments = ''.join(f'<li><span>{esc(a)}</span><strong>{esc(b)}</strong><em>{esc(c)}</em></li>' for a, b, c in TOURNAMENTS)
    partners = ''.join(f'<li>{esc(p)}</li>' for p in PARTNERS)
    gps = ''.join(f'<li><span>{n:02d}</span><div><h3>{esc(t)}</h3><p>{esc(x)}</p></div></li>' for n, (t, x) in enumerate(GPS, 1))
    legend = ''.join(f'<li><i style="background:{c}"></i><span>{esc(n)}</span><b>{v:.2f}%</b></li>' for n, v, c, _ in FEE_SPLIT)
    split = f'<div class="hal-split hal-split-v2"><div class="hal-split-head"><p class="eyebrow">WHERE YOUR PROGRAMME FEE GOES</p><h3>35.75% goes straight to coaching.</h3><p>The Academy Director and team head coaches take the largest share of every fee.</p></div><div class="hal-split-chart">{fee_donut()}</div><div class="hal-split-key"><ul class="hal-legend">{legend}</ul><p class="hal-invest"><span>{icon("pulse")}</span>INVESTING IN YOUR DEVELOPMENT</p></div></div>'
    value = ''.join(f'<li><span class="hal-value-icon">{icon(n)}</span><strong>{esc(t)}</strong></li>' for n, t in VALUE)
    glance = ''.join(f'<article><p class="eyebrow">{esc(t)}</p><p>{esc(x)}</p></article>' for t, x in GLANCE)
    club_card = f'<a class="hal-partner-card" href="https://www.hawkfootball.org.nz/" target="_blank" rel="noopener noreferrer">{image("halswell-united-logo", sizes="small")}<div><strong>Halswell United AFC</strong><span>Our club partner. Academy players play their games for Halswell United and follow the club’s pathway into senior football.</span></div></a>'
    dynasty_card = f'<a class="hal-partner-card" href="https://www.dynastysport.co.nz/" target="_blank" rel="noopener noreferrer">{image("dynasty-logo", sizes="small")}<div><strong>Dynasty Sport</strong><span>Official apparel and teamwear partner: the Academy uniform and kit.</span></div></a>'
    return f'''<section class="detail-hero hal-hero"><div class="detail-copy"><a class="back-link" href="/programmes/">{back} All programmes</a><p class="eyebrow hal-brand-eyebrow">PROTEUS SPORTS GROUP</p><h1>PROTEUS FOOTBALL<br><span>ACADEMY.</span></h1><p class="hal-partnership">In partnership with <strong>Halswell United AFC</strong> · 2027</p><div class="hal-lockup" role="img" aria-label="Halswell United AFC and Proteus Sports Group"><span class="hal-crest-badge"><img class="hal-crest-img" src="/assets/halswell-crest-white.webp" width="240" height="243" alt="" decoding="async"></span><span class="hal-x" aria-hidden="true">×</span><img class="hal-proteus-logo" src="/assets/logo.png" width="1441" height="434" alt="" decoding="async"></div><p>From 2027, the Proteus Football Academy runs in partnership with Halswell United AFC: a professional-standard development environment for boys and girls in Christchurch, built around expert coaching, individual development and a clear pathway to senior football.</p><p>It is open to Halswell United players and to the best players from other clubs and schools across the city.</p><div class="button-row">{button('Express your interest','#interest','button-lime')}{button('How places work','#places','button-outline')}</div></div><div class="detail-photo">{image('halswell-cover', eager=True)}<span class="image-caption">33-WEEK PROGRAMME · 7 ACADEMY TEAMS · ONE CLUB PATHWAY</span></div></section>
<section class="hal-facts"><div class="container hal-facts-grid">{facts}</div></section>
<section class="section hal-whats-on" id="camp"><div class="container hal-two hal-flyer-row"><figure class="hal-flyer"><a href="https://app.360player.com/registration/proteussportsgroup/cba226c9-5dde-45f6-b3d3-c2dc04e11893" target="_blank" rel="noopener noreferrer" aria-label="Register for the pre-season camp on 360Player (opens in a new tab)">{image('halswell-camp-flyer', sizes='half')}</a></figure><div><p class="eyebrow">JANUARY PERFORMANCE CAMP</p><h2>PRE-SEASON CAMP.<br><span class="text-purple">21–22 JANUARY 2027.</span></h2><p class="measure">Ready to take your game to the next level this pre-season? Proteus Sports Group is hosting two days of high-performance football training for U14 players through to senior men and women. Led by Ollie Hawkins (OFC A Licence candidate) alongside the Proteus coaching team, this is your opportunity to challenge yourself, sharpen your skills and prepare for the season ahead.</p><dl class="hal-camp-facts"><div><dt>Dates</dt><dd>Thursday 21 and Friday 22 January 2027</dd></div><div><dt>Time</dt><dd>9:00am–2:30pm each day</dd></div><div><dt>Location</dt><dd>Halswell Domain, Christchurch</dd></div><div><dt>Cost</dt><dd>$50 per day, separate from the Academy fee</dd></div><div><dt>Who</dt><dd>Open to all players, U14 onwards to men’s and women’s premier leagues. Spaces are limited.</dd></div></dl><div class="button-row"><a class="button button-primary" href="https://app.360player.com/registration/proteussportsgroup/cba226c9-5dde-45f6-b3d3-c2dc04e11893" target="_blank" rel="noopener noreferrer">Register for the camp{arrow}</a></div><p class="hal-small">Registration opens on 360Player in a new tab.</p></div></div></section>
<section class="section hal-invite" id="trials"><div class="container hal-two hal-flyer-row"><div><p class="eyebrow">PROTEUS ACADEMY · 2027 INVITATIONS</p><h2>LIMITED SPOTS.<br><span class="text-lime">TRIALS AND SELECTIONS.</span></h2><p class="measure">We are now recruiting players for our <strong>2027 Proteus Academy programme</strong>, with limited opportunities available across these age groups.</p><ul class="hal-invite-list"><li><strong>U13 Boys &amp; Girls</strong><span>Open trial sessions: Tuesday 16 February and Thursday 18 February</span></li><li><strong>U14 Boys</strong><span>Open selection opportunities</span></li><li><strong>U15 Boys</strong><span>4 positions available</span></li><li><strong>U17 Boys</strong><span>Open position-specific opportunities</span></li><li><strong>U15 Girls</strong><span>Open position-specific opportunities</span></li><li><strong>U17 Girls</strong><span>Open position-specific opportunities</span></li></ul><p class="hal-invite-note">U14 to U17: please email your playing position to <a href="mailto:oliver@proteus.nz?subject=Proteus%20Academy%202027%20%E2%80%93%20playing%20position">oliver@proteus.nz</a>.</p><div class="hal-devprog"><p class="eyebrow">NOT LOOKING FOR A FULL-TIME ACADEMY COMMITMENT?</p><h3>Academy Development Programme</h3><p>Train within our high performance development environment while you keep representing your existing club or team throughout the year.</p><ul class="tick-list">{ticks(DEV_PROGRAMME, esc, check)}</ul></div><p class="hal-invite-note">All sessions are led by our experienced Academy coaches, with opportunities tailored to each player’s development and availability. Limited positions are available across selected age groups.</p><div class="button-row">{button('Register your interest','#interest','button-lime')}<a class="button button-outline" href="mailto:oliver@proteus.nz?subject=Proteus%20Academy%202027%20%E2%80%93%20expression%20of%20interest">Email oliver@proteus.nz{arrow}</a></div></div><figure class="hal-flyer">{image('halswell-invitations', sizes='half')}</figure></div></section>
<section class="section"><div class="container"><div class="hal-glance">{glance}</div><div class="detail-intro"><p class="eyebrow">A NEW ERA FOR THE ACADEMY</p><h2>One Academy. One standard. From 2027, Proteus Sports Group leads Academy delivery in partnership with Halswell United AFC, combining the club’s identity and community with specialist high-performance expertise.</h2></div><div class="principles">{principles}</div><div class="hal-callout"><div><p class="eyebrow">OPEN TO THE BEST PLAYERS ACROSS THE CITY</p><p>The Academy is open not only to Halswell United members. The best players from across Christchurch can also be part of it. That makes the environment stronger: players train harder, competition for standards grows and the level rises for everyone.</p></div><div><p class="eyebrow">COMPETITIONS</p><p>Halswell United Academy teams will look to enter the top competitions in Canterbury, the Canterbury Development League and/or Division 1 leagues in Christchurch. League placement is decided by the competition organisers and cannot be confirmed as part of this offering.</p></div></div></div></section>
<div class="about-banner hal-banner">{image('halswell-squad', sizes='full')}<span>DEVELOPING PLAYERS. BUILDING CHARACTER. CREATING PATHWAYS.</span></div>
<section class="section hal-leaders" id="leadership"><div class="container"><div class="section-heading"><div><p class="eyebrow">LED BY EXPERIENCE</p><h2>LEADERSHIP THAT<br><span class="text-purple">SETS THE STANDARD.</span></h2></div><p>Clear direction, modern methodology and a coaching network built around every player and every team.</p></div><div class="hal-leader-grid"><article class="hal-leader">{image('halswell-henry', 'person-photo', sizes='small')}<div><p class="eyebrow">ACADEMY DIRECTOR · UEFA B LICENCE COACH</p><h3>Henry Fisher</h3><p>A UEFA B Licence coach with a degree in Football Coaching and Development. Henry joins from Aston Villa, where he coached goalkeepers in the women’s and girls’ academy and led community programmes with the Aston Villa Foundation. He is currently Junior, Youth &amp; Women’s Development Manager at North Wellington FC, and has also coached with AFC Telford United and in the USA.</p><p>“I’m looking forward to working with the players and coaches to create a positive, challenging and enjoyable environment where players can develop, reach their potential and progress along clear pathways within the game.”</p></div></article><article class="hal-leader">{image('halswell-ollie', 'person-photo', sizes='small')}<div><p class="eyebrow">PROTEUS DIRECTOR · HALSWELL UNITED MEN’S FIRST TEAM HEAD COACH</p><h3>Oliver Hawkins</h3><p>Oliver leads Proteus’ strategic direction and is also Halswell United’s Men’s First Team Head Coach, connecting the Academy’s development philosophy directly with the expectations of senior football.</p><p>Working alongside Henry, he helps players understand the technical, tactical, physical and mental steps towards the next level. Progression and selection are earned, not guaranteed.</p></div></article></div><blockquote class="hal-quote">“The Academy is about providing a holistic, quality player development pathway that any Junior Hawk, and any ambitious Christchurch player, can aspire to be part of.”<cite>Oliver Hawkins, Director, Proteus Sports Group</cite></blockquote></div></section>
<section class="section hal-standard"><div class="container hal-two"><div><p class="eyebrow">THE PROTEUS COACHING STANDARD</p><h2>QUALIFIED.<br><span class="text-purple">VETTED. INDUCTED.</span></h2><p class="measure">Coaching quality is the most important part of the Academy. Every team has a dedicated coaching group. Our partnerships, including our international connections, have helped shape our idea of the ideal environment for players to grow in Christchurch, and they bring visiting coaches and overseas methodology to the city.</p><figure class="hal-photo">{image('pa-coaches-night', sizes='half')}<figcaption>Coaches ahead of an evening session in Barcelona, January 2025.</figcaption></figure></div><ul class="tick-list tick-list-large">{ticks(STANDARD, esc, check)}</ul></div></section>
<section class="section hal-method"><div class="container"><div class="section-heading"><div><p class="eyebrow">OUR METHODOLOGY</p><h2>BRAVE WITH IT.<br><span>RELENTLESS WITHOUT IT.</span></h2></div><p>One game model, every age group, from Academy to First Team.</p></div><div class="hal-balls"><div><p class="eyebrow">WITHOUT THE BALL</p><h3>“Hard to beat. Hard to split.”</h3><ul class="tick-list">{ticks(WITHOUT_BALL, esc, check)}</ul></div><div><p class="eyebrow">WITH THE BALL</p><h3>“Brave, creative and purposeful.”</h3><ul class="tick-list">{ticks(WITH_BALL, esc, check)}</ul></div></div><div class="detail-features hal-3c">{three_c}</div><p class="hal-note">Every session, every team and every age group works to the same principles, so a player moving from U13 to the First Team is always speaking the same football language. The Youth Development Phase (U13–U17) builds the footballer; the Performance Phase (U17 to First Team) prepares them for senior amateur football. Players are placed by development need, not simply age.</p></div></section>
<section class="section hal-programme"><div class="container"><div class="section-heading"><div><p class="eyebrow">THE 2027 ACADEMY PROGRAMME</p><h2>YOUR DEVELOPMENT.<br><span class="text-purple">MAPPED OUT.</span></h2></div><p>A 33-week development journey for boys and girls, with one artificial turf and one grass session each week.</p></div><div class="hal-callout hal-callout-single"><div><p class="eyebrow">TRAIN HERE. CHOOSE YOUR PLAYING PATHWAY.</p><p>Halswell United registration is paid separately to the club. Training-only arrangements are confirmed individually with each family.</p></div></div></div></section>
<section class="section hal-gps"><div class="container hal-two"><div><p class="eyebrow">OPTIONAL ADD-ON · TITAN GPS</p><h2>TITAN GPS<br><span class="text-purple">PERFORMANCE TRACKING.</span></h2><p class="measure">Players can purchase Titan GPS units through the Academy at an additional cost. GPS performance data works with our HUDL camera technology to give a deeper insight into each player’s development.</p><p class="hal-gps-goal"><strong>The goal:</strong> combine video analysis and GPS data to help players better understand their performance and accelerate their development.</p></div><ol class="hal-gps-list">{gps}</ol></div></section>
<section class="section hal-teams"><div class="container"><div class="section-heading"><div><p class="eyebrow">YOUR TEAM. YOUR PATHWAY.</p><h2>SEVEN TEAMS.<br><span class="text-purple">EVERY PLAYER SUPPORTED.</span></h2></div><p>Each squad has a Qualified Coach, an Assistant Coach and GK Coach support.</p></div><ul class="hal-team-list">{teams}</ul></div></section>
<section class="section hal-value"><div class="container"><div class="section-heading"><div><p class="eyebrow">WHAT $34.89 A WEEK GETS YOU</p><h2>LESS THAN $18 A SESSION.<br><span class="text-purple">EVERYTHING INCLUDED.</span></h2></div><p>2 sessions a week × 33 weeks = 66 sessions. That works out at about $17.45 a session from the weekly payments, or about $25 a session all-in, including the deposit.</p></div><ul class="hal-value-grid">{value}</ul><div class="hal-also"><p class="eyebrow">ALSO INCLUDED</p><ul class="tick-list">{ticks(ALSO_INCLUDED, esc, check)}</ul></div></div></section>
<section class="section hal-places" id="places"><div class="container"><div class="section-heading"><div><p class="eyebrow">PLACES AND FEES · 2027</p><h2>YOUR PLACE.<br><span>YOUR NEXT CHAPTER.</span></h2></div><p>Coaching appointments are underway. Expressions of interest are open now.</p></div><div class="hal-fees"><article class="hal-fee-main"><p class="eyebrow">WEEKLY</p><strong>$34.89</strong><span>a week</span><p>Over the 33-week programme, after a $500 registration deposit.</p></article><article><p class="eyebrow">DEPOSIT</p><strong>$500</strong><span>deposit secures your place</span><p>Paid when you accept your offer. The balance is spread weekly.</p></article></div><p class="hal-fee-total">Total programme fee $1,651.40 incl. GST ($1,436 + GST). Same fee for every player, U13 to U17, boys and girls.</p><div class="hal-returning"><p class="eyebrow">RETURNING ACADEMY PLAYERS</p><p>Already have last year’s Academy training top and shorts? Choose the no-apparel option when you register: <strong>$31.25 a week</strong>, a total of <strong>$1,531.40 incl. GST</strong> ($120 less). Every player must have an Academy training top and shorts, so players without last year’s set purchase it with the standard fee.</p></div><p class="hal-note">The fee covers the 33-week programme and everything listed above, including a Dynasty training T-shirt and shorts. Halswell United registration is paid separately to the club. Optional tournaments are costed separately.</p>{split}<div class="hal-support"><article><p class="eyebrow">FAMILY DISCOUNT</p><h3>More than one player in the family?</h3><p>Brothers and sisters joining the Academy? Get in touch to ask about a family discount.</p><p class="hal-support-email">Email <a href="mailto:oliver@proteus.nz?subject=Family%20discount%20%E2%80%93%20Proteus%20Football%20Academy%202027">oliver@proteus.nz</a></p></article><article><p class="eyebrow">FINANCIAL HARDSHIP</p><h3>Cost shouldn’t be the barrier.</h3><p>If the fee is difficult for your family, get in touch and we’ll talk through the options with you.</p><p class="hal-support-email">Email <a href="mailto:oliver@proteus.nz?subject=Financial%20hardship%20support%20%E2%80%93%20Proteus%20Football%20Academy%202027">oliver@proteus.nz</a></p></article></div><ol class="hal-steps">{steps}</ol></div></section>
<section class="section hal-interest" id="interest"><div class="container contact-grid"><aside class="contact-details"><p class="eyebrow">EXPRESSIONS OF INTEREST ARE OPEN</p><h2>READY FOR THE<br>NEXT LEVEL?</h2><p>Choose the option that fits the player, tell us a little about them and we’ll be in touch with the next steps. Registration and payment are completed through 360Player once a place is offered, so there is nothing to pay today.</p><a class="contact-email" href="mailto:oliver@proteus.nz">oliver@proteus.nz {arrow}</a><p>Academy Director: Henry Fisher</p></aside>{forms_html(esc, arrow, sends, key_attr, outside_attr)}</div></section>
<section class="section hal-tournaments"><div class="container"><div class="section-heading"><div><p class="eyebrow">OPTIONAL · ADDITIONAL COST</p><h2>BEYOND THE<br><span class="text-purple">WEEKLY PROGRAMME.</span></h2></div><p>Selected tournaments can enhance the journey. The 33-week programme always comes first.</p></div><ul class="hal-tournament-list">{tournaments}</ul><p class="hal-note">These are promoted opportunities, not guaranteed entries. Entry, travel, accommodation and related costs are additional and are shared before you commit. 2027 dates and pricing remain subject to confirmation.</p></div></section>
<section class="section hal-pathway"><div class="container hal-two"><div><p class="eyebrow">FROM ACADEMY TO FIRST TEAM</p><h2>DEVELOP HERE.<br><span class="text-purple">EXPLORE WHAT’S NEXT.</span></h2><p class="measure">We have partners right across the game, from American universities to academies in New Zealand and overseas. Whatever a player’s ambitions, we’ll work with them and their family to find the right pathway and the right next step in their journey.</p><p class="measure">Selection is earned through development, attitude and performance. Academy membership does not guarantee First Team selection, scholarships or overseas placement.</p></div><div><p class="eyebrow">A NETWORK THAT OPENS DOORS</p><div class="hal-partner-logos">{club_card}{dynasty_card}</div><ul class="hal-partners">{partners}</ul></div></div></section>

<section class="section hal-sponsor"><div class="container hal-sponsor-inner"><div><p class="eyebrow">PARTNER WITH THE ACADEMY</p><h2>WANT TO SPONSOR<br>A TEAM OR <span class="text-lime">THE ACADEMY?</span></h2></div><div><p>Get your business in front of players and families across Christchurch’s newest football academy. Every contribution goes back to benefit the teams and players: team apparel, registrations, tournaments and more.</p><p class="hal-sponsor-email">Email <a href="mailto:oliver@proteus.nz?subject=Sponsorship%20%E2%80%93%20Proteus%20Football%20Academy%202027">oliver@proteus.nz</a></p></div></div></section>
<section class="section faq-section"><div class="container faq-grid"><div><p class="eyebrow">HERE TO HELP</p><h2>GOOD<br><span class="text-purple">QUESTIONS.</span></h2><a class="text-link" href="/contact/?interest=Proteus%20Football%20Academy%202027">Ask us something else {arrow}</a></div>{faq_html(esc)}</div></section>'''
