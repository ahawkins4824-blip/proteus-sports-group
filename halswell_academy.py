"""The Proteus Sports Group x Halswell United AFC Academy 2027 page.

Content comes from the Academy 2027 prospectus. The page takes expressions of interest only:
registration and payment are handled by Halswell United through 360Player once a place is offered.
"""

ROUTE = '/halswell-academy/'
TITLE = 'Halswell United Academy 2027'
DESCRIPTION = 'The Proteus x Halswell United AFC Academy 2027: a 33-week football development programme for boys and girls across Christchurch. Express your interest.'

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

INCLUDED = [
    'Director-led, qualified specialist coaching',
    'Qualified Coach, Assistant and GK Coach support',
    'Artificial turf and wet-weather training options',
    'Additional international coaching support',
    'Dynasty training T-shirt and shorts',
    'New team playing equipment',
    'S&C, nutrition and mental-skills workshops',
    'Academy Days and a combined session each fortnight',
    'HUDL match footage and video review',
    '360Player registration and communication',
    'Three Individual Development Plans per year',
    'The highest appropriate competition possible',
]

TEAMS = ['U13 Boys', 'U14 Boys', 'U15 Boys', 'U17 Boys', 'U13 Girls', 'U15 Girls', 'U17 Girls']

STEPS = [
    ('Offers emailed', 'Places are offered first to players already known to the Academy team, who can accept or decline. Players the Academy team believes are ready can be offered a place now.'),
    ('Accept and pay the deposit', 'Each deposit is one quarter of the package fee and is credited against it. It is not an additional fee.'),
    ('Remaining places announced', 'After offers close, we announce the places that are left. These are trialled over February.'),
    ('Register through 360Player', 'Registration and payment are completed through 360Player. Balance dates are confirmed in your offer.'),
    ('Induction and development', 'Join the programme, receive your kit and connect with your coaches.'),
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

FEE_SPLIT = [
    ('Academy Director', 20.10, True),
    ('Team head coaches', 15.65, True),
    ('Training surfaces and wet-weather options', 6.45, False),
    ('Dynasty kit: T-shirt and shorts', 6.00, False),
    ('Halswell United winter registration', 9.75, False),
    ('Administration and marketing', 2.25, False),
    ('Workshops: S&C, nutrition and mental skills', 1.35, False),
    ('Insurance', 1.10, False),
    ('Academy Day', 0.20, False),
    ('Remaining programme costs', 37.15, False)  # incl. 360Player (0.80% in the prospectus) until Oliver confirms its share,
]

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
    ('How do I secure a place?', 'Start by expressing your interest below. Places are offered by the Academy team. When you accept an offer, you pay a deposit and complete registration and payment through 360Player.'),
    ('Is GPS tracking included in the fee?', 'No. Titan GPS units are optional. Players can purchase them through the Academy at an additional cost, and the data works alongside our HUDL camera technology.'),
    ('Is there a family discount or hardship support?', 'Yes, ask us. Families with more than one player in the Academy can ask about a family discount, and families who find the fee difficult can ask about financial hardship support. Email oliver@proteus.nz or use the links in the Places and fees section.'),
    ('What does the fee include?', 'The 33-week programme and the inclusions listed on this page, a Dynasty training T-shirt and shorts, and Halswell United winter registration for players who choose to play for the club.'),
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
    club = panel(esc, arrow, sends, key_attr, 'club', 'Halswell United Academy 2027 — Halswell United player',
        'Halswell United players',
        'For players who are at Halswell United now, or who plan to play for the club in 2027. Complete the short form below and our Academy team will be in touch about the programme and a place in the Academy.',
        _player_rows('club', 'e.g. Halswell U14 Div 1'),
        message=False, labels=' data-name-label="Full Player Name" data-email-label="Primary Email address"')
    outside = panel(esc, arrow, sends, key_attr if outside_attr is None else outside_attr, 'outside', 'Halswell United Academy 2027 — Outside Halswell United',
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
    glance = ''.join(f'<article><p class="eyebrow">{esc(t)}</p><p>{esc(x)}</p></article>' for t, x in GLANCE)
    top = max(v for _, v, _ in FEE_SPLIT if v)
    bars = ''.join(f'<li class="{"hal-bar-key" if key else ""}"><span class="hal-bar-label">{esc(n)}</span><span class="hal-bar-track"><i style="width:{(v or 0) / top * 100:.1f}%"></i></span><b>{f"{v:.2f}%" if v is not None else "TBC"}</b></li>' for n, v, key in FEE_SPLIT)
    coaching = sum(v for _, v, key in FEE_SPLIT if key)
    included = 6.00 + 9.75
    split = f'<div class="hal-split"><div class="hal-split-head"><p class="eyebrow">WHERE YOUR PROGRAMME FEE GOES</p><h3>{coaching:.2f}% goes straight to coaching.</h3><p>The Academy Director and team head coaches take the largest share of every fee. Another {included:.2f}% covers your Dynasty kit and Halswell United winter registration, which are included in the package and not added on top.</p></div><ul class="hal-bars">{bars}</ul><p class="hal-note">Based on the boys’ $2,000 + GST package, before GST. Team equipment, video analysis and the 360Player system sit within remaining programme costs.</p></div>'
    club_card = f'<a class="hal-partner-card" href="https://www.hawkfootball.org.nz/" target="_blank" rel="noopener noreferrer">{image("halswell-united-logo", sizes="small")}<div><strong>Halswell United AFC</strong><span>Our club partner. Academy players play their games for Halswell United and follow the club’s pathway into senior football.</span></div></a>'
    dynasty_card = f'<a class="hal-partner-card" href="https://www.dynastysport.co.nz/" target="_blank" rel="noopener noreferrer">{image("dynasty-logo", sizes="small")}<div><strong>Dynasty Sport</strong><span>Official apparel and teamwear partner: the Academy uniform and kit.</span></div></a>'
    return f'''<section class="detail-hero hal-hero"><div class="detail-copy"><a class="back-link" href="/programmes/">{back} All programmes</a><div class="hal-crest"><span class="hal-crest-badge"><img class="hal-crest-img" src="/assets/halswell-crest-white.webp" width="240" height="243" alt="Halswell United AFC crest" decoding="async"></span><div><strong>HALSWELL UNITED AFC</strong><span>Academy 2027 · delivered by Proteus Sports Group</span></div></div><h1>HALSWELL UNITED<br><span>ACADEMY 2027.</span></h1><p>The Halswell United AFC Academy is the club’s own development programme, led by Proteus Sports Group from 2027: a professional-standard development environment for boys and girls in Christchurch, built around expert coaching, individual development and a clear pathway to senior football.</p><p>It is open to Halswell United players and to the best players from other clubs and schools across the city.</p><div class="button-row">{button('Express your interest','#interest','button-lime')}{button('How places work','#places','button-outline')}</div></div><div class="detail-photo">{image('halswell-cover', eager=True)}<span class="image-caption">33-WEEK PROGRAMME · 7 ACADEMY TEAMS · ONE CLUB PATHWAY</span></div></section>
<section class="hal-facts"><div class="container hal-facts-grid">{facts}</div></section>
<section class="section"><div class="container"><div class="hal-glance">{glance}</div><div class="detail-intro"><p class="eyebrow">A NEW ERA FOR THE ACADEMY</p><h2>One Academy. One standard. From 2027, Proteus Sports Group leads Academy delivery in partnership with Halswell United AFC, combining the club’s identity and community with specialist high-performance expertise.</h2></div><div class="principles">{principles}</div><div class="hal-callout"><div><p class="eyebrow">OPEN TO THE BEST PLAYERS ACROSS THE CITY</p><p>The Academy is open not only to Halswell United members. The best players from across Christchurch can also be part of it. That makes the environment stronger: players train harder, competition for standards grows and the level rises for everyone.</p></div><div><p class="eyebrow">COMPETITIONS</p><p>Halswell United Academy teams will look to enter the top competitions in Canterbury, the Canterbury Development League and/or Division 1 leagues in Christchurch. League placement is decided by the competition organisers and cannot be confirmed as part of this offering.</p></div></div></div></section>
<div class="about-banner hal-banner">{image('halswell-squad', sizes='full')}<span>DEVELOPING PLAYERS. BUILDING CHARACTER. CREATING PATHWAYS.</span></div>
<section class="section hal-leaders" id="leadership"><div class="container"><div class="section-heading"><div><p class="eyebrow">LED BY EXPERIENCE</p><h2>LEADERSHIP THAT<br><span class="text-purple">SETS THE STANDARD.</span></h2></div><p>Clear direction, modern methodology and a coaching network built around every player and every team.</p></div><div class="hal-leader-grid"><article class="hal-leader">{image('halswell-diego', 'person-photo', sizes='small')}<div><p class="eyebrow">ACADEMY DIRECTOR · UEFA A LICENCE COACH</p><h3>Diego Elmoudawar</h3><p>A UEFA A Licence coach with experience across Finland, Spain, Australia and Peru. His background spans head coaching, youth development, performance analysis, scouting and coach education, including work with FC TPS, Iniesta Academy and UE Cornellà.</p><p>What stood out was his detail: as an Australian with European experience in top academy environments, he brings a real commitment to development and a passion for the game.</p></div></article><article class="hal-leader">{image('halswell-ollie', 'person-photo', sizes='small')}<div><p class="eyebrow">PROTEUS DIRECTOR · HALSWELL UNITED MEN’S FIRST TEAM HEAD COACH</p><h3>Oliver Hawkins</h3><p>Oliver leads Proteus’ strategic direction and is also Halswell United’s Men’s First Team Head Coach, connecting the Academy’s development philosophy directly with the expectations of senior football.</p><p>Working alongside Diego, he helps players understand the technical, tactical, physical and mental steps towards the next level. Progression and selection are earned, not guaranteed.</p></div></article></div><blockquote class="hal-quote">“The Academy is about providing a holistic, quality player development pathway that any Junior Hawk, and any ambitious Christchurch player, can aspire to be part of.”<cite>Oliver Hawkins, Director, Proteus Sports Group</cite></blockquote></div></section>
<section class="section hal-standard"><div class="container hal-two"><div><p class="eyebrow">THE PROTEUS COACHING STANDARD</p><h2>QUALIFIED.<br><span class="text-purple">VETTED. INDUCTED.</span></h2><p class="measure">Coaching quality is the most important part of the Academy. Every team has a dedicated coaching group. Our partnerships, including our international connections, have helped shape our idea of the ideal environment for players to grow in Christchurch, and they bring visiting coaches and overseas methodology to the city.</p><figure class="hal-photo">{image('pa-coaches-night', sizes='half')}<figcaption>Coaches ahead of an evening session in Barcelona, January 2025.</figcaption></figure></div><ul class="tick-list tick-list-large">{ticks(STANDARD, esc, check)}</ul></div></section>
<section class="section hal-method"><div class="container"><div class="section-heading"><div><p class="eyebrow">OUR METHODOLOGY</p><h2>BRAVE WITH IT.<br><span>RELENTLESS WITHOUT IT.</span></h2></div><p>One game model, every age group, from Academy to First Team.</p></div><div class="hal-balls"><div><p class="eyebrow">WITHOUT THE BALL</p><h3>“Hard to beat. Hard to split.”</h3><ul class="tick-list">{ticks(WITHOUT_BALL, esc, check)}</ul></div><div><p class="eyebrow">WITH THE BALL</p><h3>“Brave, creative and purposeful.”</h3><ul class="tick-list">{ticks(WITH_BALL, esc, check)}</ul></div></div><div class="detail-features hal-3c">{three_c}</div><p class="hal-note">Every session, every team and every age group works to the same principles, so a player moving from U13 to the First Team is always speaking the same football language. The Youth Development Phase (U13–U17) builds the footballer; the Performance Phase (U17 to First Team) prepares them for senior amateur football. Players are placed by development need, not simply age.</p></div></section>
<section class="section hal-programme"><div class="container"><div class="section-heading"><div><p class="eyebrow">THE 2027 ACADEMY PROGRAMME</p><h2>YOUR DEVELOPMENT.<br><span class="text-purple">MAPPED OUT.</span></h2></div><p>A 33-week development journey for boys and girls, with one artificial turf and one grass session each week.</p></div><ul class="tick-list tick-list-large hal-included">{ticks(INCLUDED, esc, check)}</ul><div class="hal-callout hal-callout-single"><div><p class="eyebrow">TRAIN HERE. CHOOSE YOUR PLAYING PATHWAY.</p><p>Players selected into an Academy team who choose to play for Halswell United pay the full girls’ or boys’ package, which includes Halswell United winter-season registration. Training-only arrangements are confirmed individually with each family.</p></div></div></div></section>
<section class="section hal-gps"><div class="container hal-two"><div><p class="eyebrow">OPTIONAL ADD-ON · TITAN GPS</p><h2>TITAN GPS<br><span class="text-purple">PERFORMANCE TRACKING.</span></h2><p class="measure">Players can purchase Titan GPS units through the Academy at an additional cost. GPS performance data works with our HUDL camera technology to give a deeper insight into each player’s development.</p><p class="hal-gps-goal"><strong>The goal:</strong> combine video analysis and GPS data to help players better understand their performance and accelerate their development.</p></div><ol class="hal-gps-list">{gps}</ol></div></section>
<section class="section hal-teams"><div class="container"><div class="section-heading"><div><p class="eyebrow">YOUR TEAM. YOUR PATHWAY.</p><h2>SEVEN TEAMS.<br><span class="text-purple">EVERY PLAYER SUPPORTED.</span></h2></div><p>Each squad has a Qualified Coach, an Assistant Coach and GK Coach support.</p></div><ul class="hal-team-list">{teams}</ul></div></section>
<section class="section hal-places" id="places"><div class="container"><div class="section-heading"><div><p class="eyebrow">PLACES AND FEES · 2027</p><h2>YOUR PLACE.<br><span>YOUR NEXT CHAPTER.</span></h2></div><p>Coaching appointments are underway. Expressions of interest are open now.</p></div><div class="hal-fees"><article><p class="eyebrow">GIRLS’ TEAM PACKAGE</p><strong>$1,725</strong><span>$1,500 + GST · incl. GST total</span><em>U13 · U15 · U17</em><p>Deposit: $431.25 incl. GST. Remaining balance: $1,293.75.</p></article><article><p class="eyebrow">BOYS’ TEAM PACKAGE</p><strong>$2,300</strong><span>$2,000 + GST · incl. GST total</span><em>U13 · U14 · U15 · U17</em><p>Deposit: $575.00 incl. GST. Remaining balance: $1,725.00.</p></article></div><p class="hal-note">Both packages include the 33-week programme and the inclusions above, a Dynasty training T-shirt and shorts, and Halswell United registration for players who choose to play for the club. Each deposit is one quarter of the package fee and is credited against it. Optional tournaments are costed separately.</p><div class="hal-support"><article><p class="eyebrow">FAMILY DISCOUNT</p><h3>More than one player in the family?</h3><p>Brothers and sisters joining the Academy? Email us to ask about a family discount.</p><a class="button button-lime" href="mailto:oliver@proteus.nz?subject=Family%20discount%20%E2%80%93%20Halswell%20United%20Academy%202027&amp;body=Kia%20ora%20Oliver%2C%0A%0AWe%20have%20more%20than%20one%20child%20interested%20in%20the%20Halswell%20United%20Academy%202027%20and%20would%20like%20to%20ask%20about%20a%20family%20discount.%0A%0AParent%20or%20guardian%20name%3A%0APlayers%E2%80%99%20names%20and%20teams%3A%0APhone%3A%0A">Email about a family discount {arrow}</a></article><article><p class="eyebrow">FINANCIAL HARDSHIP</p><h3>Cost shouldn’t be the barrier.</h3><p>If the fee is difficult for your family, email us and we’ll talk through the options with you.</p><a class="button button-lime" href="mailto:oliver@proteus.nz?subject=Financial%20hardship%20support%20%E2%80%93%20Halswell%20United%20Academy%202027&amp;body=Kia%20ora%20Oliver%2C%0A%0AWe%20would%20like%20to%20ask%20about%20financial%20hardship%20support%20for%20the%20Halswell%20United%20Academy%202027.%0A%0AParent%20or%20guardian%20name%3A%0APlayer%E2%80%99s%20name%20and%20team%3A%0APhone%3A%0AAnything%20you%20would%20like%20us%20to%20know%3A%0A">Email about hardship support {arrow}</a></article></div>{split}<ol class="hal-steps">{steps}</ol></div></section>
<section class="section hal-interest" id="interest"><div class="container contact-grid"><aside class="contact-details"><p class="eyebrow">EXPRESSIONS OF INTEREST ARE OPEN</p><h2>READY FOR THE<br>NEXT LEVEL?</h2><p>Choose the option that fits the player, tell us a little about them and we’ll be in touch with the next steps. Registration and payment are completed through 360Player once a place is offered, so there is nothing to pay today.</p><a class="contact-email" href="mailto:oliver@proteus.nz">oliver@proteus.nz {arrow}</a><p>Academy Director: Diego Elmoudawar</p></aside>{forms_html(esc, arrow, sends, key_attr, outside_attr)}</div></section>
<section class="section hal-tournaments"><div class="container"><div class="section-heading"><div><p class="eyebrow">OPTIONAL · ADDITIONAL COST</p><h2>BEYOND THE<br><span class="text-purple">WEEKLY PROGRAMME.</span></h2></div><p>Selected tournaments can enhance the journey. The 33-week programme always comes first.</p></div><ul class="hal-tournament-list">{tournaments}</ul><p class="hal-note">These are promoted opportunities, not guaranteed entries. Entry, travel, accommodation and related costs are additional and are shared before you commit. 2027 dates and pricing remain subject to confirmation.</p></div></section>
<section class="section hal-pathway"><div class="container hal-two"><div><p class="eyebrow">FROM ACADEMY TO FIRST TEAM</p><h2>DEVELOP HERE.<br><span class="text-purple">EXPLORE WHAT’S NEXT.</span></h2><p class="measure">Our connection with Platform Sports Management helps interested players and families explore overseas college sport and study pathways. This is an opportunities connection, not a guaranteed scholarship, placement or professional contract. Any Platform service fees, travel and overseas study costs are separate from the Academy package unless expressly agreed.</p><p class="measure">Selection is earned through development, attitude and performance. Academy membership does not guarantee First Team selection, scholarships or overseas placement.</p></div><div><p class="eyebrow">A NETWORK THAT OPENS DOORS</p><div class="hal-partner-logos">{club_card}{dynasty_card}</div><ul class="hal-partners">{partners}</ul></div></div></section>

<section class="section faq-section"><div class="container faq-grid"><div><p class="eyebrow">HERE TO HELP</p><h2>GOOD<br><span class="text-purple">QUESTIONS.</span></h2><a class="text-link" href="/contact/?interest=Halswell%20United%20Academy%202027">Ask us something else {arrow}</a></div>{faq_html(esc)}</div></section>'''
