"""Build the portable static conference site with Python 3."""
import json
from html import escape
from pathlib import Path

root = Path(__file__).parent
out = root / 'dist'
committees = json.loads((root / 'committees.json').read_text())
cmt_url = 'https://cmt3.research.microsoft.com/CINS2027'
cmt_link = f'<a class="btn" href="{cmt_url}">Sign in to Microsoft CMT</a>'
cmt_acknowledgement = (
    'The Microsoft CMT service was used for managing the peer-reviewing process for this conference. '
    'This service was provided for free by Microsoft and they bore all expenses, including costs '
    'for Azure cloud services as well as for software development and support.'
)
tracks = json.loads((root / 'tracks.json').read_text())
name = 'International Conference on Computational Intelligence and Network Systems'
editions = {
    '2025': ('25–26 November', 'IEEE Xplore', 'https://ieeexplore.ieee.org/xpl/conhome/11411931/proceeding'),
    '2024': ('28–29 October', 'IEEE Xplore', 'https://ieeexplore.ieee.org/xpl/conhome/10862984/proceeding'),
    '2023': ('18–20 October', 'Springer', 'https://link.springer.com/book/10.1007/978-3-031-48984-6#overview'),
}
brand = '<a class="brand" href="/" aria-label="CINS home"><img width="42" height="42" src="/assets/mark.svg" alt="">CINS</a>'
archive = {'https://cins2026.com/': 'CINS 2026'}
archive.update({f'/previousedition{year}/': 'CINS '+year for year in editions})
conference_dates = '10–11 November 2027'
chairs = [
    ('Dr. Prasad Chaugule', 'prasad', 'prasad'),
    ('Dr. Sachin Patil', 'sachin', 'sachin'),
    ('Dr. Sachit Mishra', 'sachit', 'sachit'),
    ('Dr. Sampriti Soor', 'sampriti', 'sampritisoor'),
]


def mail(local):
    address = local + '@dubai.bits-pilani.ac.in'
    return f'<a href="mailto:{address}">{address}</a>'


inbox = mail('cins2027')
menu = {
    '/': 'Home',
    '/members/': 'Organizer',
    '/callforpaper/': 'Call for Papers',
    '/submission-guidelines/': 'Submission',
    '/registrationfees/': 'Registration',
    'Previous Editions': archive,
    '/keynotespeakers/': 'Keynote Speakers',
    '/workshop/': 'Workshop',
    '/contact/': 'Contact',
}


def nav(items, current):
    parts = []
    for key, label in items.items():
        if isinstance(label, dict):
            parts.append(f'<details><summary>{key}</summary><div>{nav(label, current)}</div></details>')
        else:
            active = ' aria-current="page"' if key == current else ''
            parts.append(f'<a href="{key}"{active}>{label}</a>')
    return ''.join(parts)


def rows(data):
    return '<dl>'+''.join(f'<div><dt>{key}</dt><dd>{value}</dd></div>' for key, value in data.items())+'</dl>'


def page(route, title, intro, action, content, *, target='#content', extra='', theme='dark', label='CINS 2027'):
    path = out / '404.html' if route == '404' else out / route / 'index.html'
    path.parent.mkdir(exist_ok=True)
    current = f'/{route}/' if route else '/'
    heading = title if route else 'CINS <span>2027</span>'
    description = f'{title} | CINS 2027' if route else f'CINS 2027 | 5th {name}'
    html = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{description}</title><meta name="description" content="{description} at BITS Pilani, Dubai Campus.">
<link rel="icon" href="/assets/mark.svg"><link rel="stylesheet" href="/style.css">
<script defer src="/site.js"></script></head>
<body><a href="#main" class="skip">Skip to content</a>
<header><div class="bar">{brand}<button aria-expanded="false" aria-controls="nav" aria-label="Menu"><span></span></button>
<nav id="nav">{nav(menu, current)}</nav></div></header>
<main id="main">
<section class="hero {theme}">
<img class="backdrop" fetchpriority="high" src="/assets/{route or 'campus'}.webp" alt="">
<div class="wrap poster">
<div class="label">{label}</div>
<h1>{heading}</h1>
<p>{intro}</p>
<div class="actions"><a class="btn" href="{target}">{action}</a>{extra}</div>
</div>
<button type="button" class="scroll-down" aria-label="Scroll down"></button>
</section>
<div id="content">{content}</div>
</main>
<footer>
<div class="logos">
<img loading="lazy" src="/assets/ieee.png" alt="IEEE United Arab Emirates Section">
<img loading="lazy" src="/assets/bits.png" alt="BITS Pilani, Dubai Campus">
<img loading="lazy" src="/assets/privacy.png" alt="IEEE Digital Privacy">
</div>
<div class="wrap">{brand}<span>{conference_dates}<br>BITS Pilani, Dubai Campus<br>{inbox}</span>
<a href="/schedule/">Tentative schedule</a><a href="/contact/">Contact</a><a href="#main">Back to top</a></div></footer>
</body></html>"""
    path.write_text(html.replace('href="https://', 'target="_blank" rel="noopener noreferrer" href="https://'))


page('404', '404', 'The link may have changed, or this page may have moved.',
     'Back to CINS 2027', '', target='/', label='CINS 2027 · Page not found',
     extra='<a class="outline" href="/contact/">Contact the organisers</a>', theme='paper error-page')

deadlines = {
    'Paper submission': '31 July 2027',
    'Acceptance notification': '30 August 2027',
    'Camera-ready paper': '7 September 2027',
    'Early bird registration': '15 September 2027',
    'Registration deadline': '30 September 2027',
}
dates = rows({'Conference': conference_dates, **deadlines})
page('', 'CINS 2027',
     '5th International Conference on<br>Computational Intelligence<br>and Network Systems',
     'Important dates', f"""
<section class="wrap split" id="about"><h2>About CINS</h2><div>
<p class="lead">CINS brings researchers and industry practitioners to Dubai to share work on intelligent computing and networked systems.</p>
<p>The Department of Computer Science at BITS Pilani, Dubai Campus hosts the conference. Research spans machine learning, connected devices, computing, security and emerging technologies.</p>
<a href="/callforpaper/#tracks">Explore research tracks</a></div></section>
<section class="band" id="dates"><div class="wrap split"><div><h2>Important dates</h2><p>Fifth edition · Dubai, UAE</p><a href="/schedule/">Tentative schedule</a></div>{dates}</div></section>
<section class="host" id="host">
<img loading="lazy" src="/assets/host-university.avif" alt="Panorama of BITS Pilani, Dubai Campus">
<div class="wrap"><h2>Host university</h2><p>BITS Pilani, Dubai Campus</p>
<a href="/contact/">Campus and contact details</a></div></section>
<section class="wrap split"><h2>Department of Computer Science</h2><div>
<p>The department has taught students at the Dubai campus since it opened in 2000. Its programmes span computer science, software systems and data science.</p>
<p>Dubai International Academic City, Al Rowaiyah First, Dubai, P.O. Box 345055, UAE</p>
<a href="/members/">Meet the committees</a></div></section>""",
     theme='home', label=f'{conference_dates} · BITS Pilani, Dubai Campus', target='#dates',
     extra='<a class="outline" href="/callforpaper/">Call for Papers</a>')

artwork = {'Intelligent Systems':3, 'Internet of Things':4, 'Computing':2,
           'Security and Privacy':5, 'Emerging Technologies':6}
def accordion(title, image, count, entries, anchor=''):
    identifier = f' id="{anchor}"' if anchor else ''
    return f"""<details class="track"{identifier}>
<summary><img alt="" loading="lazy" src="/assets/{image}.webp">
<span><small>{count}</small>{escape(title)}</span></summary>
<ul>{entries}</ul></details>"""


panels = []
for track, items in tracks.items():
    entries = ''.join(f'<li>{escape(item)}</li>' for item in items)
    panels.append(accordion(track, artwork[track], f'{len(items)} research topics', entries))

page('callforpaper', 'Call for Papers',
     'CINS 2027 invites original, unpublished research across five conference tracks.',
     'Explore the tracks', f"""
<section id="tracks" class="wrap tracks"><h2>Conference tracks</h2>
{''.join(panels)}</section>
<section id="submission" class="band"><div class="wrap split"><h2>Paper submission</h2>
<div><p>Choose the track that best fits your paper. CINS 2027 will use Microsoft CMT. Submit by <strong>{deadlines['Paper submission']}</strong>.</p>
{cmt_link}
<p>{cmt_acknowledgement}</p><p>
<a href="/submission-guidelines/">Submission guidelines and templates</a></p></div></div></section>""",
     theme='paper', target='#tracks', extra='<a class="outline" href="/submission-guidelines/">Submission guidelines</a>')

page('submission-guidelines', 'Submission',
     'CINS 2027 will use Microsoft CMT for paper submissions. The opening date is pending.',
     'View guidelines', f"""
<section class="wrap split" id="cmt"><h2>Paper submission</h2><div>
<p>Paper submission deadline: <strong>{deadlines['Paper submission']}</strong>.</p>
<p>Sign in with your Microsoft CMT account. When submissions open, select CINS 2027 and check the conference name and year before uploading your paper.</p>
{cmt_link}
<p>{cmt_acknowledgement}</p></div></section>
<section class="wrap split"><h2>Manuscript preparation</h2><div>
<p class="lead">Submit original research that has not been published or submitted for review elsewhere.</p>
<p>Use the conference template to organise your paper, figures and references. The 2027 page limit and file requirements are pending confirmation.</p>
<a class="btn" href="https://www.ieee.org/conferences/publishing/templates.html">IEEE manuscript templates</a></div></section>
<section class="band"><div class="wrap split"><h2>Publication ethics</h2><div>
<p>Authors share responsibility for the originality of the manuscript and for crediting prior work.</p>
<p><a href="https://www.ieee.org/publications/rights/plagiarism/plagiarism.html">Plagiarism guidelines</a> · <a href="https://conferences.ieeeauthorcenter.ieee.org/author-ethics/ethical-requirements/">Author ethics</a></p></div></div></section>
<section class="wrap split"><h2>Author resources</h2><div>
<p>These Microsoft CMT guides explain how to create an account and complete the submission form.</p>
<p><a href="https://cmt3.research.microsoft.com/docs/help/general/account-creation.html">Create a CMT account</a> · <a href="https://cmt3.research.microsoft.com/docs/help/author/author-submission-form.html">CMT submission guide</a></p></div></section>""")
def roster(title, members):
    anchor = section_id(title)
    people = ''.join(
        f'<li><strong>{escape(person)}</strong><span>{escape(affiliation)}</span></li>'
        for person, affiliation in members
    )
    return accordion(title, anchor.split('-')[0], f'{len(members)} members', people, anchor)


def section_id(title):
    return title.lower().replace(' ', '-')


def portrait(person, image, detail=''):
    return (f'<li><div class="portrait {image}">'
            f'<img loading="lazy" src="/assets/{image}.webp" alt=""></div>'
            f'<strong>{person}</strong>{detail}</li>')



def profile_links(linkedin, github):
    return (f'<div class="profile-links"><a href="{linkedin}">LinkedIn</a>'
            f'<a href="{github}">GitHub</a></div>')


leaders = {
    'Chief Patron': [portrait('Prof. V. Ramgopal Rao', 'rao', 'Vice Chancellor, BITS Pilani, India')],
    'Patron': [
        portrait('Prof. Souri Banerjee', 'banerjee', 'Director, BITS Pilani, Dubai Campus'),
        portrait('Prof. Pranav M. Pawar', 'pawar', 'Head of Computer Science, BITS Pilani, Dubai Campus'),
    ],
    'Conference Chairs': [portrait(person, image, mail(local)) for person, image, local in chairs],
    'Conference Co-Chair': [portrait('Prof. Shadi Atalla', 'atalla', 'University of Dubai, UAE. IEEE Senior Member')],
    'Technical Coordination Team': [
        portrait('Armaan Mhate', 'armaan-coord',
                 profile_links('https://linkedin.com/in/armaaxs', 'https://github.com/armaaxs')),
        portrait('Avyukt Chamria', 'avyukt-coord',
                 profile_links('https://www.linkedin.com/in/avyukt-chamria-094689311/', 'https://github.com/Cymiee')),
        portrait('Het Patel', 'het-coord',
                 profile_links('https://www.linkedin.com/in/het-patel-1bb76a266/', 'https://github.com/Hetpatel01021111')),
    ],
    'Technical Program Chair': [],
}


def leadership(title, people):
    listing = '<ul>' + ''.join(people) + '</ul>' if people else ''
    return f'<section class="leadership" id="{section_id(title)}"><h2>{title}</h2>{listing}</section>'


jump_links = ''.join(f'<a href="#{section_id(title)}">{title}</a>' for title in committees)
page('members', 'Organizer', 'The Department of Computer Science at BITS Pilani, Dubai Campus hosts the fifth edition of CINS.',
     'View committees', f"""
<div class="wrap directory"><a href="#chief-patron">Conference leadership</a>{jump_links}</div>
<div class="wrap leadership-list">{''.join(leadership(title, people) for title, people in leaders.items())}</div>
<section class="wrap tracks roster"><h2>Committees</h2>
{''.join(roster(title, members) for title, members in committees.items())}</section>""")


page('schedule', 'Tentative schedule', f'{conference_dates} · BITS Pilani, Dubai Campus<br>Session times and rooms will be announced here.',
     'View important dates', f'<section class="wrap split"><h2>Important dates</h2>{dates}</section>')

fee_columns = '<th scope="col">Early bird</th><th scope="col">Reg<span class="full-word">ular</span><span class="short-word">.</span></th>'
fees = {
    'Students (UG/PG)': (160, 200, 200, 240),
    'Academics and research scholars': (200, 240, 240, 280),
    'Industry professionals': (260, 300, 300, 340),
    'Attendees (non-presenters)': (100, 100, 100, 100),
}
fee_rows = []
for category, amounts in fees.items():
    prices = ''.join(f'<td>${amount}</td>' for amount in amounts)
    fee_rows.append(f'<tr><th scope="row">{category}</th>{prices}</tr>')

page('registrationfees', 'Registration', f'{conference_dates} · Dubai, UAE<br>Find your fee and check the registration requirements before paying.',
     'View fees', f"""
<section class="wrap fees"><h2>Registration fees</h2>
<table><caption>Fees in USD · 1 USD = 3.67 AED</caption>
<thead><tr><th rowspan="2" scope="col">Participant</th><th colspan="2" scope="colgroup">IEEE members</th>
<th colspan="2" scope="colgroup">Non-members</th></tr>
<tr>{fee_columns * 2}</tr></thead>
<tbody>{''.join(fee_rows)}</tbody></table>
<p>Early bird registration closes <strong>{deadlines['Early bird registration']}</strong>. The registration deadline is <strong>{deadlines['Registration deadline']}</strong>.</p></section>
<section class="band"><div class="wrap split"><h2>Registration requirements</h2><div>
<p>Every accepted paper must be registered and presented. At least one author must register and attend the conference. Papers that are not presented will be excluded from publication.</p>
<p>Authors must also sign the copyright transfer form.</p></div></div></section>
<section class="wrap split"><h2>Registration and payment</h2><div>
<p><strong>2027 payment access is pending.</strong> Wait for confirmation from the conference team before making a payment.</p>
<ol><li>Keep your conference paper ID ready. The expected format is <strong>2027CINS</strong> followed by three digits. For example, paper 2 becomes 2027CINS002, paper 12 becomes 2027CINS012 and paper 143 becomes 2027CINS143.</li>
<li>Once registration opens, sign in to the <a href="https://admission.bits-dubai.ac.ae/fee/portal_login_conf24.php">BPDC payment portal</a> and check your name, affiliation and paper details. Report any errors to {inbox} before paying.</li>
<li>Select your registration category, pay the corresponding fee and save your confirmation.</li></ol></div></section>
<section class="band"><div class="wrap split"><h2>IEEE UAE Section</h2><p>Complimentary registration is available to IEEE UAE Section representatives and selected student volunteers, covering at least five IEEE members and ten IEEE student members. Final confirmation is due at least one month before the conference.</p></div></section>""")
page('keynotespeakers', 'Keynote Speakers', 'The keynote programme for the fifth edition of CINS is under construction.',
     'Programme details', """<section class="wrap split"><h2>Keynote sessions</h2><div>
<p class="lead">Speaker names, talk titles and abstracts will appear here once the programme is confirmed.</p>
<a href="/schedule/">Tentative schedule</a></div></section>""")
page('workshop', 'Workshop', 'The CINS 2027 workshop programme is under construction.',
     'Workshop enquiries', f'<section class="wrap split"><h2>Workshop enquiries</h2><div><p>The topic, chairs and schedule will be announced here. For enquiries, contact {inbox}.</p></div></section>')

for year, (days, publisher, url) in editions.items():
    page('previousedition'+year, 'CINS '+year, f'{name}<br>{days} {year} · Dubai, UAE',
         'Find proceedings', f"""<section class="wrap split"><h2>Proceedings</h2><div>
<p class="lead">Browse the papers from CINS {year} in the {publisher} collection.</p>
<a class="btn" href="{url}">View papers on {publisher}</a></div></section>""", label='Previous editions')

directory = {person: mail(local) for person, _, local in chairs}
page('contact', 'Contact', f'Department of Computer Science<br>BITS Pilani, Dubai Campus<br>{inbox}',
     'Conference chairs', f"""<section class="wrap split"><div><h2>Conference chairs</h2>
<p>For general enquiries, contact {inbox}.</p></div>{rows(directory)}</section>
<section class="band"><div class="wrap split"><h2>Visit the campus</h2><div>
<p>Dubai International Academic City, Dubai, United Arab Emirates</p>
<a href="https://www.google.com/maps/search/?api=1&amp;query=BITS+Pilani+Dubai+Campus">View campus map</a></div></div></section>""")
