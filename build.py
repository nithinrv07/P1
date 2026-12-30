"""Builds the five HTML pages with a shared header and footer.
Edit the page bodies below, then run:  python3 build.py
"""

import re

FONTS = ('https://fonts.googleapis.com/css2?family=Caveat:wght@700&family=Lexend:wght@500;600;700'
         '&family=Merriweather:wght@900&family=Nunito+Sans:ital,wght@0,400;0,600;0,700;0,800;1,600&display=swap')

PHONE1, PHONE1_TEL = '+91 93448 47179', '+919344847179'
PHONE2, PHONE2_TEL = '+91 80560 01503', '+918056001503'
WA = 'https://wa.me/919344847179'
EMAIL = 'caliber4edu@gmail.com'
ADDRESS = 'First Floor, Krupa Villa, 1, Varadharajapuram Main Rd, opposite to VST Gym, Pallikaranai / Medavakkam, Chennai, Tamil Nadu 600100'
MAPS = 'https://www.google.com/maps/search/?api=1&query=Caliber+Education+Varadharajapuram+Main+Rd+Pallikaranai+Chennai+600100'

ICONS = {
 'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 'chat': '<path d="M3 21l1.7-5A8.5 8.5 0 1 1 8 19.3z"/><path d="M9 9.5c.3 2.6 2.4 4.7 5 5"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 'pin': '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
 'calc': '<path d="M4 7h6M7 4v6M14 7h6M4.5 15.5l5 5M9.5 15.5l-5 5M14 16h6M14 20h6"/>',
 'book': '<path d="M3 5c3-1 6-1 9 1 3-2 6-2 9-1v14c-3-1-6-1-9 1-3-2-6-2-9-1z"/><path d="M12 6v14"/>',
 'sigma': '<path d="M18 5H6l6 7-6 7h12"/>',
 'gear': '<circle cx="12" cy="12" r="3.5"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9 7 7M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1"/>',
 'bolt': '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 'trophy': '<path d="M8 4h8v5a4 4 0 0 1-8 0zM8 6H4c0 3 2 5 4 5M16 6h4c0 3-2 5-4 5M12 13v4M9 21h6M10 17h4v4h-4z"/>',
 'cap': '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5M22 9v6"/>',
 'bridge': '<path d="M2 18h20M4 18v-6M20 18v-6M2 12c4 0 6-5 10-5s6 5 10 5M8 18v-4M12 18v-6M16 18v-4"/>',
 'people': '<circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.5 2.7-6 6-6s6 2.5 6 6"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14c3 0 5 2 5 5"/>',
 'chart': '<path d="M3 20h18M6 16v-4M11 16V8M16 16v-6M20 5l-5 4-4-2-5 4"/>',
 'check': '<path d="m5 12 5 5 9-10"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'root': '<path d="M2 13h3l3 7 5-16h9"/><path d="m14 10 5 6M19 10l-5 6"/>',
 'integral': '<path d="M13 3.5c-1.6-1-4 0-4 2.5v12c0 2.5-2.4 3.5-4 2.5"/><path d="m15 11 5 6M20 11l-5 6"/>',
 'lotus': '<path d="M12 20c-4.5 0-8.5-2.2-9.5-5.5 3.2-1 6.6.2 9.5 2.6 2.9-2.4 6.3-3.6 9.5-2.6-1 3.3-5 5.5-9.5 5.5z"/><path d="M12 17c-2.2-2.2-3.2-5-3-8.5 1.4.6 2.4 1.7 3 3.2.6-1.5 1.6-2.6 3-3.2.2 3.5-.8 6.3-3 8.5z"/>',
 'target': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
}

def ic(name):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            + re.sub(r'<(path|circle|rect) ', r'<\1 pathLength="1" ', ICONS[name]) + '</svg>')

PAGES = [('index.html', 'Home'), ('about.html', 'About us'), ('courses.html', 'Courses'),
         ('gallery.html', 'Gallery'), ('contact.html', 'Contact us')]

def header(cur):
    links = ''.join('<a href="%s"%s>%s</a>' % (f, ' aria-current="page"' if f == cur else '', n) for f, n in PAGES)
    return '''<div class="wipe" aria-hidden="true"><img src="assets/logo-shield.png" alt=""></div>
<header class="top"><nav class="nav" aria-label="Main">
<a class="brand" href="index.html"><img src="assets/logo-shield.png" alt="" width="44" height="44"><span class="word"><b>Caliber</b> <span>Education</span><small>Learning made simple</small></span></a>
<div class="links" id="links">%s</div>
<button class="menu" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="links"><i></i><i></i><i></i></button>
</nav><div class="progress" aria-hidden="true"></div></header>''' % links

FOOTER = '''<footer>
<div class="wrap">
<div class="cols">
<div><a class="brand" href="index.html"><img src="assets/logo-shield.png" alt="" width="44" height="44"><span class="word"><b>Caliber</b> <span>Education</span></span></a>
<p>Specialised coaching in Mathematics: CBSE Grades 6 to 12, IIT-JEE Foundation, Math Olympiad, Quantitative Aptitude and Engineering Maths.</p></div>
<div><h3>Explore</h3><ul>%s</ul></div>
<div><h3>Call us</h3><ul><li><a href="tel:%s">%s</a></li><li><a href="tel:%s">%s</a></li><li><a href="%s">WhatsApp us</a></li><li><a href="mailto:%s">%s</a></li></ul></div>
<div><h3>Visit us</h3><p>%s</p><a href="%s">Open in Google Maps →</a></div>
</div>
<div class="legal"><span>© <span class="year">2026</span> Caliber Education, Pallikaranai / Medavakkam, Chennai</span><a href="https://www.calibereducation.in">www.calibereducation.in</a></div>
</div>
</footer>''' % (''.join('<li><a href="%s">%s</a></li>' % p for p in PAGES), PHONE1_TEL, PHONE1, PHONE2_TEL, PHONE2, WA, EMAIL, EMAIL, ADDRESS, MAPS)

def page(fname, title, search, desc, body):
    html = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="claude:search" content="%s">
<meta name="description" content="%s">
<link rel="icon" href="assets/logo-shield.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="%s">
<link rel="stylesheet" href="styles.css?v=12">
</head>
<body>
%s
<main>
%s
</main>
%s
<script src="main.js?v=12"></script>
</body>
</html>
''' % (title, search, desc, FONTS, header(fname), body, FOOTER)
    open(fname, 'w').write(html)

# ---------- shared pieces ----------

SYMBOLS = '''<g fill="#f5c842" opacity=".3" font-family="Lexend,sans-serif" font-size="34" font-weight="600">
<text class="float" x="70" y="70">π</text><text class="float f2" x="330" y="46">√</text><text class="float f3" x="700" y="40">÷</text>
<text class="float f2" x="880" y="70">∑</text><text class="float" x="1130" y="150">∞</text><text class="float f3" x="30" y="190">×</text></g>'''

DESK = '<rect x="-100" y="318" width="1400" height="60" fill="#0a1d4b"/><rect x="-100" y="318" width="1400" height="4" fill="#2b5bd0"/>'

HOME_SCENE = '''<svg viewBox="0 0 1200 360" preserveAspectRatio="xMidYMax slice" role="img" aria-label="An animated maths exercise book: a quadratic equation is solved line by line and each step gets a gold tick, while a compass draws a circle and a paper plane loops overhead.">
<defs>
<pattern id="rule" width="8" height="24" patternUnits="userSpaceOnUse"><rect y="23" width="8" height="1" fill="#d5ddf3"/></pattern>
<linearGradient id="fold" x1="0" x2="1"><stop offset="0" stop-color="#0d255f" stop-opacity="0"/><stop offset=".5" stop-color="#0d255f" stop-opacity=".14"/><stop offset="1" stop-color="#0d255f" stop-opacity="0"/></linearGradient>
</defs>
''' + SYMBOLS + '''
<path d="M-60 92 C150 12 300 142 470 72 S760 12 880 92 S1100 142 1280 42" fill="none" stroke="#fff" stroke-opacity=".18" stroke-width="2" stroke-dasharray="4 10" id="pp"/>
<g><polygon points="0,0 -30,-11 -21,0 -30,11" fill="#fff"/><polygon points="0,0 -21,0 -30,11" fill="#c9d4f2"/><animateMotion dur="14s" repeatCount="indefinite" rotate="auto"><mpath href="#pp"/></animateMotion></g>
''' + DESK + '''
<!-- books and cap -->
<rect x="60" y="280" width="240" height="38" rx="5" fill="#7d1f2e"/><rect x="282" y="286" width="12" height="26" fill="#f4ecd8"/><rect x="80" y="295" width="150" height="6" rx="3" fill="#e4aa16" opacity=".85"/>
<rect x="80" y="244" width="210" height="36" rx="5" fill="#e4aa16"/><rect x="274" y="250" width="10" height="24" fill="#fff8e6"/><rect x="96" y="258" width="120" height="5" rx="2" fill="#0d255f"/>
<rect x="70" y="212" width="220" height="32" rx="5" fill="#1d4fb8"/><rect x="274" y="217" width="10" height="22" fill="#eef2ff"/><rect x="88" y="225" width="130" height="5" rx="2" fill="#f5c842"/>
<path d="M140 190 L140 206 Q180 222 220 206 L220 190 Z" fill="#081a45"/>
<polygon points="108,184 180,162 252,184 180,206" fill="#0b2a72" stroke="#2b5bd0" stroke-width="2"/>
<path d="M180 184 L238 190" stroke="#e4aa16" stroke-width="3"/><circle cx="180" cy="184" r="5" fill="#e4aa16"/>
<g class="bob"><path d="M238 190 V218" stroke="#e4aa16" stroke-width="3"/><rect x="232" y="214" width="12" height="18" rx="3" fill="#e4aa16"/></g>
<!-- notebook -->
<rect x="398" y="126" width="424" height="200" rx="10" fill="#000" opacity=".25"/>
<rect x="388" y="114" width="214" height="204" rx="8" fill="var(--page)"/><rect x="598" y="114" width="214" height="204" rx="8" fill="var(--page)"/>
<rect x="388" y="114" width="424" height="204" fill="url(#rule)"/>
<path d="M420 114 V318" stroke="#f0a3ab" stroke-width="1.5"/>
<rect x="588" y="114" width="24" height="204" fill="url(#fold)"/>
<text x="430" y="139" font-family="Caveat,cursive" font-weight="700" font-size="21" fill="#7d1f2e">Solve:</text>
<g font-family="Caveat,cursive" font-weight="700" font-size="26" fill="#0d255f">
<text x="430" y="164" textLength="124" lengthAdjust="spacingAndGlyphs">x² + 5x + 6 = 0</text>
<text x="430" y="212" textLength="140" lengthAdjust="spacingAndGlyphs">(x + 2)(x + 3) = 0</text>
<text x="430" y="260" textLength="96" lengthAdjust="spacingAndGlyphs">x = −2, −3</text>
</g>
<g class="cover"><rect x="426" y="142" width="166" height="28" fill="var(--page)"/><rect x="426" y="142" width="166" height="28" fill="url(#rule)"/></g>
<g class="cover c2"><rect x="426" y="190" width="166" height="28" fill="var(--page)"/><rect x="426" y="190" width="166" height="28" fill="url(#rule)"/></g>
<g class="cover c3"><rect x="426" y="238" width="166" height="28" fill="var(--page)"/><rect x="426" y="238" width="166" height="28" fill="url(#rule)"/></g>
<g fill="none" stroke="#e4aa16" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round">
<path class="tick" pathLength="1" d="M562 152 l7 8 l14 -16"/><path class="tick t2" pathLength="1" d="M576 200 l7 8 l14 -16"/><path class="tick t3" pathLength="1" d="M534 248 l7 8 l14 -16"/></g>
<path d="M616 250 H800 M776 132 V306" stroke="#8a97c4" stroke-width="1.5"/>
<path class="draw" pathLength="1" d="M646 142 Q706 378 766 142" fill="none" stroke="#1d4fb8" stroke-width="3.5" stroke-linecap="round"/>
<circle cx="688" cy="250" r="5" fill="#7d1f2e" class="glow"/><circle cx="724" cy="250" r="5" fill="#7d1f2e" class="glow"/>
<text x="618" y="300" font-family="Caveat,cursive" font-weight="700" font-size="20" fill="#7d1f2e">roots at −3 and −2</text>
<g class="pen" style="transform:translate(640px,300px)"><g transform="rotate(-52) scale(.9)">
<polygon points="0,0 18,-7 18,7" fill="#f1cf9a"/><polygon points="0,0 6,-2.5 6,2.5" fill="#222"/>
<rect x="18" y="-7" width="100" height="14" fill="#e4aa16"/><rect x="18" y="-2" width="100" height="4" fill="#c88f05"/>
<rect x="118" y="-7" width="12" height="14" fill="#c9ccd6"/><rect x="130" y="-7" width="14" height="14" rx="3" fill="#ff8fa3"/></g></g>
<!-- compass -->
<g transform="rotate(-3 965 251)"><rect x="860" y="188" width="210" height="126" rx="4" fill="var(--page)"/></g>
<circle class="circ" pathLength="1" cx="965" cy="252" r="44" fill="none" stroke="#1d4fb8" stroke-width="3"/>
<g class="spin" style="transform-origin:965px 252px">
<path d="M987 170 L965 252 M987 170 L1009 252" stroke="#c9d1e8" stroke-width="6" stroke-linecap="round"/>
<rect x="982" y="148" width="10" height="22" rx="3" fill="#e4aa16"/><circle cx="987" cy="170" r="7" fill="#e4aa16"/>
<circle cx="965" cy="252" r="3" fill="#0d255f"/><polygon points="1004,244 1014,244 1009,256" fill="#0d255f"/></g>
<!-- calculator -->
<rect x="1096" y="206" width="86" height="112" rx="12" fill="#1d4fb8" stroke="#2b5bd0" stroke-width="2"/>
<rect x="1106" y="216" width="66" height="24" rx="4" fill="var(--page)"/>
<text x="1166" y="234" text-anchor="end" font-family="Lexend,sans-serif" font-size="14" font-weight="600" fill="#0d255f">3.1416</text>
<g fill="#ffffff" opacity=".9"><rect x="1108" y="250" width="16" height="12" rx="3"/><rect x="1131" y="250" width="16" height="12" rx="3"/><rect x="1154" y="250" width="16" height="12" rx="3"/>
<rect x="1108" y="268" width="16" height="12" rx="3"/><rect x="1131" y="268" width="16" height="12" rx="3"/><rect x="1154" y="268" width="16" height="12" rx="3"/>
<rect x="1108" y="286" width="16" height="12" rx="3"/><rect x="1131" y="286" width="16" height="12" rx="3"/></g>
<rect class="glow" x="1154" y="286" width="16" height="12" rx="3" fill="#e4aa16"/>
</svg>'''

def cycle_block(intro):
    names = [('Learn', 'Introduce concepts clearly and systematically.'),
             ('Understand', 'Explore the reasoning behind mathematical methods.'),
             ('Practice', 'Reinforce learning with carefully designed exercises.'),
             ('Apply', 'Use concepts to solve different and increasingly challenging problems.'),
             ('Assess', 'Identify strengths and areas requiring improvement.'),
             ('Improve', 'Provide focused practice and guidance to continuously strengthen skills.')]
    import math
    nodes = ''
    for k, (n, _) in enumerate(names):
        a = math.radians(-90 + 60 * k)
        x, y = 260 + 190 * math.cos(a), 260 + 190 * math.sin(a)
        nodes += ('<g class="node"><circle cx="%.1f" cy="%.1f" r="56" fill="#ffffff" stroke="#0d255f" stroke-width="4"/>'
                  '<text x="%.1f" y="%.1f" text-anchor="middle" font-family="Lexend,sans-serif" font-size="19" font-weight="600" fill="#0d255f">%s</text></g>') % (x, y, x, y + 7, n)
    steps = ''.join('<li><div><b>%s</b><span>%s</span></div></li>' % s for s in names)
    return '''<div class="split">
<div class="cycle rv"><svg viewBox="0 0 520 520" role="img" aria-label="The Caliber learning cycle: Learn, Understand, Practice, Apply, Assess and Improve, repeating in a circle.">
<circle cx="260" cy="260" r="190" fill="none" stroke="var(--line)" stroke-width="16"/>
<circle cx="260" cy="260" r="190" fill="none" stroke="#e4aa16" stroke-width="4" stroke-dasharray="6 14" opacity=".8"/>
<g class="orbit"><circle cx="260" cy="70" r="16" fill="#e4aa16" stroke="#fff" stroke-width="4"/></g>
''' + nodes + '''
<image href="assets/logo-shield.png" x="205" y="170" width="110" height="108"/>
<text x="260" y="330" text-anchor="middle" font-family="Lexend,sans-serif" font-size="21" font-weight="600" fill="var(--ink)">Learn → Improve</text>
<text x="260" y="356" text-anchor="middle" font-family="Nunito Sans,sans-serif" font-size="18" fill="var(--muted)">and round again</text>
</svg></div>
<div>''' + intro + '<ol class="steps cyc">' + steps + '</ol></div></div>'

def cta(title, text):
    return '''<section class="band"><div class="wrap"><div class="cta rv">
<img class="deco" src="assets/logo-shield.png" alt="">
<div><h2>%s</h2><p>%s</p></div>
<div class="cta-row"><a class="btn blue" href="contact.html">Send an enquiry</a><a class="btn line" href="tel:%s">%s Call %s</a></div>
</div></div></section>''' % (title, text, PHONE1_TEL, ic('phone'), PHONE1[4:])

PROGRAMMES = [
 ('Foundation level', 'Mathematics for Grades 6–8', 'calc', 'Build strong foundations in arithmetic, algebra, geometry and problem-solving while developing confidence with mathematics.', 'courses.html#grade-7'),
 ('Intermediate level', 'Mathematics for Grades 9–10', 'root', 'Strengthen conceptual understanding, improve problem-solving skills and prepare systematically for school and board examinations.', 'courses.html#grade-10'),
 ('Advanced level', 'Mathematics for Grades 11–12', 'sigma', 'Focused learning to develop deeper mathematical understanding, accuracy and exam readiness.', 'courses.html#grade-12'),
 ('Expert level', 'Engineering & Diploma courses', 'integral', 'Developing a specialist level of mathematical understanding and real-world applications, to be future ready.', 'contact.html'),
 ('Skill programme', 'Maths Fluency Builder', 'bolt', 'Develop faster and more accurate calculation skills through structured practice in number sense, mental mathematics and essential mathematical operations.', 'courses.html#mental-maths'),
 ('Competitive', 'Olympiad & Competitive Mathematics', 'trophy', 'Challenge mathematical thinking with logical reasoning, analytical problems and higher-order problem-solving.', 'courses.html#olympiad'),
 ('Competitive', 'IIT-JEE Foundation', 'cap', 'Build the conceptual depth and problem-solving mindset required for advanced mathematics and future competitive examinations.', 'contact.html'),
 ('Mind & focus', 'Young Minds Program (YMP)', 'lotus', 'Boost focus, memory and concentration through yoga asanas, mudras, pranayama and brain games.', 'courses.html#young-minds'),
]

def prog_cards(items, linktext='Learn more'):
    return '<div class="grid">' + ''.join(
        '<article class="card rv"><div class="ico">%s</div><span class="tag">%s</span><h3>%s</h3><p>%s</p><a class="more" href="%s">%s</a></article>'
        % (ic(i), t, h, d, l, linktext if not l.startswith('contact') else 'Enquire') for t, h, i, d, l in items) + '</div>'

# ---------- HOME ----------
home = '''<section class="hero band">
<div class="wrap">
<div class="hero-top">
<div>
<h1>Building strong foundations. <span class="gold">Creating confident learners.</span></h1>
<p class="lead">Focused Mathematics coaching for Grades 6–12 (CBSE), now at Pallikaranai / Medavakkam, Chennai.</p>
<ul class="pills"><li>Concept clarity</li><li>Maths fluency</li><li>Problem solving</li><li>Exam readiness</li></ul>
<div class="cta-row"><a class="btn gold" href="contact.html">Enquire now</a><a class="btn line" href="courses.html">View courses</a></div>
</div>
<aside class="info" aria-label="Quick facts">
<h2>Specialised coaching in Mathematics</h2>
<ul>
<li>''' + ic('check') + '''<span>CBSE Grades 6 to 12, IIT-JEE Foundation and Math Olympiad</span></li>
<li>''' + ic('phone') + '''<span><a href="tel:''' + PHONE1_TEL + '">93448 47179</a> · <a href="tel:' + PHONE2_TEL + '''">80560 01503</a></span></li>
<li>''' + ic('pin') + '''<span>First Floor, Krupa Villa, Varadharajapuram Main Rd, opposite VST Gym, Pallikaranai / Medavakkam</span></li>
</ul>
</aside>
</div>
<div class="scene">''' + HOME_SCENE + '''</div>
</div>
</section>
<div class="marquee" aria-label="Programmes offered"><div class="track">''' + ''.join('<span>%s</span>' % t for t in ['Mathematics coaching, CBSE 6–12', 'IIT-JEE Foundation', 'Math Olympiad', 'Mental Maths', 'Quantitative Aptitude', 'Engineering Mathematics', 'Bridge Course', 'Young Minds Program'] * 2) + '''</div></div>

<section class="band"><div class="wrap split">
<div class="rv">
<h2>Give your child a stronger foundation in mathematics</h2>
<p class="lead">Mathematics becomes easier when concepts are understood, not simply memorised.</p>
<p>At Caliber Education, we focus on helping students understand the <em>why</em> behind the method, practise systematically, and develop the confidence to approach problems independently.</p>
<p>Whether a student needs to strengthen fundamentals, improve school performance, build mathematical fluency, or prepare for more challenging problems, our structured learning approach helps them progress step by step.</p>
<a class="more" href="about.html">About Caliber Education</a>
</div>
<div class="card rv" aria-label="Step by step progress">
<h3>Step by step, at the student’s pace</h3>
<div class="ladder">
<div><b>Strengthen fundamentals</b><i style="--w:46%"></i></div>
<div><b>Improve school performance</b><i style="--w:64%"></i></div>
<div><b>Build mathematical fluency</b><i style="--w:82%"></i></div>
<div><b>Prepare for challenging problems</b><i style="--w:100%"></i></div>
</div>
</div>
</div></section>

<section class="band soft"><div class="wrap">
''' + cycle_block('<h2>The Caliber learning approach</h2><p class="lead">We believe lasting improvement in mathematics happens through a structured learning cycle.</p>') + '''
</div></section>

<section class="band"><div class="wrap">
<div class="head"><div><h2>Learning programmes for every stage</h2><p class="lead">From Grade 6 – 12 (CBSE), Competitive exams, Engineering and diploma mathematics.</p></div><a class="btn blue" href="courses.html">View all courses</a></div>
''' + prog_cards(PROGRAMMES[:4]) + '''
</div></section>

<section class="band navyband"><div class="wrap split">
<div class="rv">
<p class="quote">Because knowing the answer is not enough.</p>
<p class="lead" style="margin-top:20px">We don’t just teach students to solve today’s problem. We prepare them to solve the next one independently.</p>
<a class="btn gold" href="about.html#why">Why Caliber Education</a>
</div>
<ol class="steps rv" style="counter-reset:s">
<li><div><b>Clarity before speed</b><span>Understanding comes first, then speed.</span></div></li>
<li><div><b>Thinking before formula</b><span>Knowing when, why and how to use a formula.</span></div></li>
<li><div><b>Foundation before advancement</b><span>Essential concepts are strengthened first.</span></div></li>
<li><div><b>Progress before perfection</b><span>Consistent progress, learning from mistakes.</span></div></li>
</ol>
</div></section>
''' + cta('Give your child a stronger foundation in mathematics', 'Visit us at Pallikaranai / Medavakkam, call us, or send an enquiry and we’ll get back to you as soon as possible.')

home = home.replace('<ol class="steps rv" style="counter-reset:s">', '<ol class="steps plain rv">')

# ---------- ABOUT ----------
blocks = [('Foundation', 420, '#ffffff'), ('Clarity', 340, '#1d4fb8'), ('Confidence', 260, '#7d1f2e'), ('Excellence', 180, '#e4aa16')]
bsvg = ''
for k, (n, w, c) in enumerate(blocks):
    y = 272 - 42 * (k + 1)
    tc = '#0d1b3e' if c in ('#e4aa16', '#ffffff') else '#ffffff'
    bsvg += ('<g class="drop" style="animation-delay:%.2fs"><rect x="%d" y="%d" width="%d" height="38" rx="8" fill="%s"/>'
             '<rect x="%d" y="%d" width="%d" height="5" rx="2" fill="#fff" opacity=".18"/>'
             '<text x="600" y="%d" text-anchor="middle" font-family="Lexend,sans-serif" font-size="18" font-weight="600" fill="%s">%s</text></g>') % (
        .2 + .25 * k, 600 - w // 2, y, w, c, 600 - w // 2 + 8, y + 5, w - 16, y + 26, tc, n)
ABOUT_SCENE = '''<svg viewBox="0 0 1200 300" preserveAspectRatio="xMidYMax slice" role="img" aria-label="Blocks stack up: foundation, clarity, confidence and excellence, topped with Caliber's gold tick.">
''' + SYMBOLS + '''
<rect x="-100" y="272" width="1400" height="40" fill="#0a1d4b"/><rect x="-100" y="272" width="1400" height="4" fill="#2b5bd0"/>
<g fill="none" stroke="#f5c842" stroke-opacity=".45" stroke-width="2">
<circle class="circ" pathLength="1" cx="230" cy="190" r="62"/><path d="M168 190 H292 M230 128 V252"/>
<path class="draw" pathLength="1" d="M900 250 A90 90 0 0 1 1080 250 Z"/><path d="M990 250 L1050 190"/></g>
''' + bsvg + '''
<path class="drop" style="animation-delay:1.3s" d="M578 84 l14 14 l28 -30" fill="none" stroke="#f5c842" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
</svg>'''

PRINCIPLES = [
 ('Clarity before speed', 'Speed is valuable, but understanding comes first. We build conceptual clarity before expecting students to work faster.',
  '<svg class="pic" viewBox="0 0 200 120" aria-hidden="true"><path d="M30 96 A70 70 0 0 1 170 96" fill="none" stroke="var(--line)" stroke-width="14" stroke-linecap="round"/><path d="M30 96 A70 70 0 0 1 100 26" fill="none" stroke="#e4aa16" stroke-width="14" stroke-linecap="round"/><g class="needle"><path d="M100 96 L100 40" stroke="#0d255f" stroke-width="5" stroke-linecap="round"/></g><circle cx="100" cy="96" r="9" fill="#7d1f2e"/></svg>'),
 ('Thinking before formula', 'Formulas are important, but knowing when, why and how to use them matters more. Students learn to analyse problems, recognise patterns and choose an appropriate approach.',
  '<svg class="pic" viewBox="0 0 200 120" aria-hidden="true"><circle class="glow" cx="70" cy="52" r="34" fill="#f5c842"/><path d="M58 84 h24 v14 h-24z" fill="#0d255f"/><path d="M60 60 l10 10 l10 -10" fill="none" stroke="#7d1f2e" stroke-width="4"/><text x="118" y="70" font-family="Caveat,cursive" font-weight="700" font-size="34" fill="#1d4fb8">f(x)</text></svg>'),
 ('Foundation before advancement', 'Strong Mathematics is built on strong fundamentals. We identify and strengthen essential concepts before progressing to more advanced learning.',
  '<svg class="pic" viewBox="0 0 200 120" aria-hidden="true">' + ''.join('<rect class="drop" style="animation-delay:%.1fs" x="%d" y="%d" width="38" height="20" rx="3" fill="%s"/>' % (0.1 * i, x, y, c) for i, (x, y, c) in enumerate([(40, 92, '#0d255f'), (81, 92, '#0d255f'), (122, 92, '#0d255f'), (60, 69, '#1d4fb8'), (101, 69, '#1d4fb8'), (81, 46, '#e4aa16')])) + '<path d="M90 22 l6 7 l12 -13" fill="none" stroke="#7d1f2e" stroke-width="4" stroke-linecap="round"/></svg>'),
 ('Progress before perfection', 'Every student learns differently. We focus on consistent progress, helping students learn from mistakes and become more confident with every step.',
  '<svg class="pic" viewBox="0 0 200 120" aria-hidden="true"><path d="M24 100 H180" stroke="var(--line)" stroke-width="2"/><path class="draw" pathLength="1" d="M28 92 L60 80 L84 86 L112 60 L140 66 L172 28" fill="none" stroke="#1d4fb8" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="172" cy="28" r="7" fill="#e4aa16"/><circle cx="84" cy="86" r="5" fill="#7d1f2e"/></svg>'),
]

about = '''<section class="hero band page-hero">
<div class="wrap">
<div class="hero-top">
<div>
<h1>Guided by experience. <span class="gold">Driven by passion.</span></h1>
<p class="lead">Caliber Education is led by Mrs. Levae Pushpa, a postgraduate in Engineering with over a decade of experience in teaching, coaching and mentoring students.</p>
</div>
<aside class="info"><h2>Our commitment: learning made simple</h2><p style="margin:0">A strong foundation creates clarity, clarity builds confidence, and confidence inspires excellence.</p></aside>
</div>
<div class="scene">''' + ABOUT_SCENE + '''</div>
</div>
</section>

<section class="band"><div class="wrap split">
<div class="rv">
<h2>Led by Mrs. Levae Pushpa</h2>
<p>Her academic expertise, extensive teaching experience and passion for education form the foundation of Caliber Education’s commitment to quality learning.</p>
<p>Under her leadership, Caliber Education focuses on building a learning environment where <strong>academic excellence</strong>, <strong>individual attention</strong> and <strong>continuous improvement</strong> remain central to every student’s educational journey.</p>
</div>
<div class="card founder rv">
<svg class="seal" viewBox="0 0 120 120" aria-hidden="true"><defs><path id="sp" d="M60 60 m-45 0 a45 45 0 1 1 90 0 a45 45 0 1 1 -90 0"/></defs><circle cx="60" cy="60" r="58" fill="#e4aa16"/><circle cx="60" cy="60" r="54" fill="none" stroke="#0d255f" stroke-width="1"/><circle cx="60" cy="60" r="38" fill="#f5c842" stroke="#0d255f" stroke-width="1.5"/><g class="ring"><text font-family="Lexend,sans-serif" font-size="9.5" font-weight="600" fill="#0d255f" letter-spacing="1"><textPath href="#sp" textLength="280" lengthAdjust="spacing">CALIBER EDUCATION ★ LEARNING MADE SIMPLE ★</textPath></text></g><path d="M43 61 l11 12 l24 -27" fill="none" stroke="#0d255f" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div><h3>Mrs. Levae Pushpa</h3><p>Center head &amp; Lead trainer</p>
<ul class="facts"><li>Postgraduate in Engineering</li><li>Over a decade of teaching, coaching and mentoring</li><li>Specialised coaching in Mathematics</li></ul></div>
</div>
</div></section>

<section class="band soft"><div class="wrap split">
<div class="rv"><h2>Our commitment: learning made simple</h2>
<p class="quote">To make learning easier to understand, meaningful to experience, and rewarding to pursue.</p></div>
<div class="rv"><p class="lead">At Caliber Education, we believe that a strong foundation creates clarity, clarity builds confidence, and confidence inspires excellence.</p><p>That is our purpose, and it shapes every class, worksheet and review we do with a student.</p></div>
</div></section>

<section class="band" id="why"><div class="wrap">
<div class="head"><div><h2>Why Caliber Education? Because knowing the answer is not enough.</h2>
<p class="lead">At Caliber Education, we believe Mathematics should be understood, not simply memorised. Students should know why a method works, how to approach an unfamiliar problem, and what to do when the solution is not immediately obvious. That is where real mathematical confidence begins.</p></div></div>
<h3 style="font-size:24px;margin-bottom:18px">The Caliber difference: four principles</h3>
<div class="princ">''' + ''.join('<article class="card rv">%s<h3>%s</h3><p>%s</p></article>' % (svg, h, d) for h, d, svg in PRINCIPLES) + '''</div>
</div></section>

<section class="band soft"><div class="wrap">
''' + cycle_block('<h2>How learning happens at Caliber</h2><p class="lead">We don’t just teach students to solve today’s problem. We prepare them to solve the next one independently.</p>') + '''
</div></section>
''' + cta('Come and meet us at Pallikaranai / Medavakkam', 'Talk to us about your child’s grade, school and goals, and we’ll suggest the right programme.')

# ---------- COURSES ----------
steps_svg = ''
labels = [['Grades 6–8'], ['Grades 9–10'], ['Grades 11–12'], ['Olympiad &amp;', 'Competitive Maths'], ['Engineering &amp;', 'Diploma']]
cols = ['#2b5bd0', '#1d4fb8', '#1a43a0', '#7d1f2e', '#e4aa16']
for k, lines in enumerate(labels):
    x, top = 70 + 214 * k, 270 - (50 + 40 * k)
    tc = '#0d1b3e' if k == 4 else '#fff'
    txt = ''.join('<tspan x="%d" dy="%d">%s</tspan>' % (x + 104, 0 if j == 0 else 20, t) for j, t in enumerate(lines))
    steps_svg += ('<g class="drop" style="animation-delay:%.2fs"><rect x="%d" y="%d" width="208" height="%d" rx="8" fill="%s"/>'
                  '<rect x="%d" y="%d" width="192" height="5" rx="2" fill="#fff" opacity=".2"/>'
                  '<text y="%d" text-anchor="middle" font-family="Lexend,sans-serif" font-size="17" font-weight="600" fill="%s">%s</text></g>') % (
        .15 * k, x, top, 270 - top + 10, cols[k], x + 8, top + 6, top + 31, tc, txt)
COURSE_SCENE = '''<svg viewBox="0 0 1200 290" preserveAspectRatio="xMidYMax slice" role="img" aria-label="A gold token hops up five steps: Grades 6 to 8, Grades 9 to 10, Grades 11 to 12, Olympiad and Competitive Maths, and Engineering and Diploma.">
''' + SYMBOLS + '''
<rect x="-100" y="272" width="1400" height="40" fill="#0a1d4b"/><rect x="-100" y="272" width="1400" height="4" fill="#2b5bd0"/>
''' + steps_svg + '''
<g class="hop" style="transform:translate(1030px,36px)"><circle r="20" fill="#f5c842" stroke="#fff" stroke-width="4"/><path d="M-8 0 l5 6 l11 -12" fill="none" stroke="#0d255f" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>
</svg>'''

# phone version: the same five steps as rows, climbing upwards
msteps = ''
mlabels = ['Grades 6–8', 'Grades 9–10', 'Grades 11–12', 'Olympiad &amp; Competitive Maths', 'Engineering &amp; Diploma']
for k, n in enumerate(mlabels):
    y, w = 370 - 12 - (k + 1) * 66, 300 + 64 * k
    tc = '#0d1b3e' if k == 4 else '#fff'
    msteps += ('<g class="drop" style="animation-delay:%.2fs"><rect x="22" y="%d" width="%d" height="58" rx="10" fill="%s"/>'
               '<text x="40" y="%d" font-family="Lexend,sans-serif" font-size="23" font-weight="600" fill="%s">%s</text></g>') % (
        .15 * k, y, w, cols[k], y + 37, tc, n)
COURSE_SCENE_M = ('<svg class="m" viewBox="0 8 600 362" preserveAspectRatio="xMidYMax meet" aria-hidden="true">'
    '<rect x="-100" y="358" width="800" height="40" fill="#0a1d4b"/><rect x="-100" y="358" width="800" height="4" fill="#2b5bd0"/>'
    + msteps +
    '<g class="hopm" style="transform:translate(548px,57px)"><circle r="17" fill="#f5c842" stroke="#fff" stroke-width="4"/><path d="M-7 0 l4 5 l10 -11" fill="none" stroke="#0d255f" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g></svg>')

courses = '''<section class="hero band page-hero">
<div class="wrap">
<div class="hero-top">
<div>
<h1>Learning programmes designed for every stage</h1>
<p class="lead">Specialised coaching in Mathematics. From Grade 6 – 12 (CBSE), Competitive exams, Quantitative Aptitude, Engineering and diploma mathematics.</p>
</div>
<aside class="info"><h2>Not sure which programme fits?</h2><p style="margin:0 0 14px">Tell us the class and school, and we’ll guide you.</p><a class="btn blue" href="contact.html">Send an enquiry</a></aside>
</div>
<div class="scene steps">''' + COURSE_SCENE.replace('<svg ', '<svg class="d" ', 1) + COURSE_SCENE_M + '''</div>
</div>
</section>

<section class="band"><div class="wrap">
<div class="head"><div><h2>All programmes</h2><p class="lead">Different programmes across foundation, advanced, expert and competitive levels.</p></div></div>
''' + prog_cards(PROGRAMMES, 'See details') + '''
<div class="also rv"><h3>Also offered</h3><ul>
<li>''' + ic('bridge') + '''<span><b>Bridge Course</b> CBSE Grades 9 to 12</span></li>
<li>''' + ic('chart') + '''<span><b>Quantitative Aptitude</b></span></li>
</ul></div>
</div></section>

<section class="band soft" id="syllabus-section"><div class="wrap">
<div class="head"><div><h2 id="sylTitle">CBSE Grade programs</h2><p class="lead">What each grade covers, grouped into six skill areas. Choose a grade.</p></div></div>
<div class="tabs" id="gradeTabs" role="tablist" aria-label="Choose a grade"></div>
<div class="syl" id="syllabus" role="tabpanel" aria-labelledby="sylTitle"></div>
</div></section>

<section class="band"><div class="wrap">
<div class="head"><div><h2>Featured programmes</h2><p class="lead">Programmes that build speed, depth and focus alongside school maths.</p></div></div>
<div class="feature">
<article class="fbox rv" id="olympiad">
<span class="tag" style="background:#e4aa16;color:#0d1b3e">Enrol now · limited seats</span>
<h3>Foundation Math Olympiad Training</h3>
<p>Build a strong mathematical foundation and prepare for National and International Olympiads.</p>
<dl><dt>Eligibility</dt><dd>Grades 6, 7 and 8</dd><dt>Duration</dt><dd>6-month course</dd><dt>Modules</dt><dd>Module 1 (3 months) and Module 2 (3 months). All modules are independent of each other.</dd><dt>Fee</dt><dd><span class="price">₹2,500</span> per module</dd><dt>Starts</dt><dd>During every academic year</dd></dl>
<a class="btn gold" href="contact.html">Enquire about Olympiad training</a>
</article>
<article class="fbox alt rv" id="mental-maths">
<span class="tag">4-week programme</span>
<h3>Mental Maths Training</h3>
<p>Make your child faster, sharper and smarter, with stronger basics for a brighter future.</p>
<dl><dt>Your child will learn</dt><dd>Lightning-fast calculations, sharper memory and concentration, more confidence, better academic performance and logical thinking.</dd>
<dt>Highlights</dt><dd>Powerful mental maths techniques, step-by-step concept building, fun activities and speed drills, worksheets and practice sessions, certified and experienced trainers.</dd>
<dt>Suitable for</dt><dd>Grades 6, 7 and 8</dd><dt>Timings</dt><dd>Flexible timings, weekend batches available</dd></dl>
<a class="btn blue" href="contact.html">Book a spot</a>
</article>
<article class="fbox ymp rv" id="young-minds">
<span class="tag">2026–27 · limited seats</span>
<h3>Young Minds Program (YMP)</h3>
<p class="tri">Focus · Memory · Concentration</p>
<p>Boost your mind and focus with a calm, structured routine for young learners.</p>
<dl><dt>What students practise</dt><dd><ul class="ticks"><li>Yoga asanas</li><li>Mudras</li><li>Pranayama techniques</li><li>Brain games &amp; activities</li></ul></dd>
<dt>Benefits</dt><dd><ul class="ticks"><li>Improves focus &amp; memory</li><li>Reduces stress &amp; anxiety</li><li>Enhances academic performance</li></ul></dd>
<dt>Highlights</dt><dd><ul class="ticks"><li>Daily focus exercises</li><li>Breathing techniques</li><li>Fun brain challenges</li><li>Relaxation &amp; mindfulness</li></ul></dd>
<dt>Batches</dt><dd>Weekday &amp; weekend batches</dd></dl>
<div class="cta-row"><a class="btn gold" href="contact.html">Enquire about YMP</a><p class="offer"><b>20% off</b> on course fee · limited seats</p></div>
</article>
</div>
</div></section>
''' + cta('Find the right programme for your child', 'Call us or send an enquiry with the student’s class and school.')

# ---------- GALLERY ----------
G = [
 ('specialised-coaching', 'Specialised coaching in Mathematics', 'posters'),
 ('cbse-syllabus-update', 'CBSE Maths new syllabus update, 2026–27', 'posters'),
 ('our-programs', 'Our programmes', 'posters'),
 ('maths-made-simple-6-8', 'Maths made simple, Grades 6 to 8', 'posters'),
 ('olympiad-training', 'Foundation Math Olympiad training', 'posters'),
 ('mental-maths', '4-week Mental Maths training', 'posters'),
 ('grade-7', 'Grade 7 programme', 'grades'), ('grade-8', 'Grade 8 programme', 'grades'),
 ('grade-9', 'Grade 9 programme', 'grades'), ('grade-10', 'Grade 10 programme', 'grades'),
 ('grade-11', 'Grade 11 programme', 'grades'), ('grade-12', 'Grade 12 programme', 'grades'),
 ('young-minds', 'Young Minds Program (YMP), 2026–27', 'posters'),
 ('banner', 'Caliber Education banner', 'posters'),
]
GROUPS = [('posters', 'Programmes &amp; posters'), ('grades', 'CBSE grade programme sheets')]
gallery = '''<section class="hero band page-hero">
<div class="wrap"><div class="hero-top" style="padding-bottom:clamp(32px,4vw,56px)">
<div><h1>Gallery</h1><p class="lead">Posters, programme sheets and updates from Caliber Education. Tap any picture to view it full size.</p></div>
<aside class="info"><h2>Visit the centre</h2><p style="margin:0 0 14px">First Floor, Krupa Villa, Varadharajapuram Main Rd, Pallikaranai / Medavakkam.</p><a class="btn blue" href="contact.html">Get directions</a></aside>
</div></div>
</section>
<section class="band"><div class="wrap">
''' + ''.join(
    '<div class="ghead rv"><h2 id="g-%s">%s</h2><span>%d pictures</span></div><div class="masonry" aria-labelledby="g-%s">' % (cat, name, sum(1 for g in G if g[2] == cat), cat)
    + ''.join('<button type="button" class="shot" data-cat="%s" data-full="assets/gallery/%s.jpg" style="animation-delay:%dms"><img src="assets/gallery/%s-sm.jpg" alt="%s" loading="lazy"><span>%s</span></button>' % (c, f, 40 * i, f, t, t)
              for i, (f, t, c) in enumerate(g for g in G if g[2] == cat)) + '</div>'
    for cat, name in GROUPS) + '''
</div></section>
<dialog id="lightbox" aria-label="Picture viewer"><div class="lb"><img id="lbImg" src="assets/gallery/banner.jpg" alt=""><p id="lbCap"></p>
<div class="lbbar"><button type="button" id="lbPrev" aria-label="Previous picture">‹</button><button type="button" id="lbClose" aria-label="Close">×</button><button type="button" id="lbNext" aria-label="Next picture">›</button></div></div></dialog>
''' + cta('See it for yourself', 'Come and meet us at the centre, or send an enquiry to book a visit.')

# ---------- CONTACT ----------
BUILDING = '''<svg viewBox="0 0 480 260" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Animated map: a route leads to the Caliber Education pin on Varadharajapuram Main Road, opposite VST Gym.">
<rect width="480" height="260" fill="#0f2766"/>
<g fill="#16347d">
<rect x="12" y="14" width="92" height="40" rx="6"/><rect x="12" y="64" width="92" height="44" rx="6"/>
<rect x="136" y="14" width="22" height="94" rx="6"/><rect x="246" y="78" width="118" height="32" rx="6"/>
<rect x="394" y="14" width="80" height="40" rx="6"/><rect x="394" y="64" width="80" height="40" rx="6"/>
<rect x="12" y="180" width="92" height="40" rx="6"/>
<rect x="262" y="184" width="46" height="36" rx="6"/><rect x="318" y="182" width="46" height="38" rx="6"/><rect x="136" y="232" width="228" height="40" rx="6"/>
<rect x="394" y="172" width="80" height="44" rx="6"/><rect x="394" y="226" width="80" height="40" rx="6"/>
</g>
<path d="M28 222 q-8 -16 8 -26 q14 -14 30 0 q18 6 8 24 z" fill="#1f7a4d" opacity=".8"/>
<g fill="none" stroke="#2e56b8" stroke-linecap="round">
<path d="M120 -10 V270" stroke-width="18"/><path d="M380 -10 V270" stroke-width="18"/><path d="M-10 238 H120" stroke-width="14"/>
<path id="mainrd" d="M-20 150 C120 120 300 175 500 135" stroke-width="30"/>
</g>
<path d="M-20 150 C120 120 300 175 500 135" fill="none" stroke="#f5c842" stroke-opacity=".35" stroke-width="2" stroke-dasharray="10 12"/>
<text font-family="Lexend,sans-serif" font-size="10" font-weight="600" letter-spacing="1.2" fill="#dbe3fb" dy="-18"><textPath href="#mainrd" startOffset="50%">VARADHARAJAPURAM MAIN RD</textPath></text>
<g><rect x="164" y="182" width="84" height="38" rx="6" fill="#1d4fb8"/><path d="M177 201 h18 M179 195 v12 M193 195 v12" stroke="#f5c842" stroke-width="3" stroke-linecap="round" fill="none"/><text x="202" y="205" font-family="Lexend,sans-serif" font-size="10" font-weight="700" fill="#fff">VST GYM</text></g>
<g><rect x="166" y="80" width="68" height="40" rx="6" fill="#eef1fb"/><rect x="162" y="76" width="76" height="8" rx="3" fill="#7d1f2e"/><g fill="#f5c842"><rect class="win" x="174" y="90" width="14" height="10" rx="2"/><rect class="win" x="193" y="90" width="14" height="10" rx="2"/><rect class="win" x="212" y="90" width="14" height="10" rx="2"/></g><rect x="192" y="106" width="16" height="14" rx="2" fill="#1d4fb8"/></g>
<circle class="ripple" cx="200" cy="100" r="30" fill="none" stroke="#f5c842" stroke-width="3"/><circle class="ripple r2" cx="200" cy="100" r="30" fill="none" stroke="#f5c842" stroke-width="3"/>
<path class="route" pathLength="1" d="M80 238 H110 Q120 238 120 228 V150 Q120 140 132 140 C150 139 170 146 188 145 Q200 145 200 134 V128" fill="none" stroke="#f5c842" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
<g><circle cx="80" cy="238" r="9" fill="#fff"/><circle cx="80" cy="238" r="4" fill="#1d4fb8"/><text x="70" y="224" font-family="Lexend,sans-serif" font-size="11" font-weight="700" fill="#fff">You</text></g>
<circle r="7" fill="#fff" stroke="#f5c842" stroke-width="3"><animateMotion dur="6s" repeatCount="indefinite" keyTimes="0;0.55;1" keyPoints="0;1;1" calcMode="linear" path="M80 238 H110 Q120 238 120 228 V150 Q120 140 132 140 C150 139 170 146 188 145 Q200 145 200 134 V128"/></circle>
<g class="pinbob"><path d="M200 80 c-13 -15 -22 -24 -22 -37 a22 22 0 1 1 44 0 c0 13 -9 22 -22 37 z" fill="#e4aa16" stroke="#fff" stroke-width="3"/><circle cx="200" cy="43" r="15.5" fill="#0d255f"/><image href="assets/logo-shield.png" x="187" y="30" width="26" height="26"/></g>
<g class="chip"><rect x="234" y="24" width="176" height="46" rx="12" fill="#fff"/><path d="M234 42 l-9 6 l9 6 z" fill="#fff"/><text x="246" y="44" font-family="Merriweather,Georgia,serif" font-size="13.5" font-weight="900" fill="#e4aa16">Caliber <tspan fill="#1d4fb8">Education</tspan></text><text x="246" y="60" font-family="Lexend,sans-serif" font-size="10" font-weight="600" fill="#41507a">Krupa Villa · First Floor</text></g>
</svg>'''

SUBJECTS = ['Mathematics (school)', 'IIT-JEE Foundation', 'Math Olympiad', 'Mental Maths', 'Quantitative Aptitude', 'Engineering Maths', 'Bridge Course', 'Young Minds Program']
GRADES = ['Grade 6', 'Grade 7', 'Grade 8', 'Grade 9', 'Grade 10', 'Grade 11', 'Grade 12', 'Diploma', 'Engineering', 'College', 'Other']

contact = '''<section class="hero band page-hero">
<div class="wrap"><div class="hero-top">
<div><h1>Get in touch</h1><p class="lead">Get in touch with us over a call, via e-mail or just come and meet us!</p>
<div class="cta-row"><a class="btn gold" href="tel:''' + PHONE1_TEL + '">' + ic('phone') + ' Call ' + PHONE1[4:] + '''</a><a class="btn line" href="''' + WA + '">' + ic('chat') + ''' WhatsApp us</a></div></div>
<div class="building">''' + BUILDING + '''</div>
</div></div>
</section>

<section class="band"><div class="wrap contact">
<form id="enquiry" novalidate>
<h2>Leave a message or enquiry</h2>
<p class="lead" style="font-size:17px">If you have any questions for us, fill in the form below and we will get back to you as soon as possible. Fields marked <em style="color:var(--maroon);font-style:normal">*</em> are needed.</p>
<div class="fields">
<div class="f"><label for="student">Name of the student <em>*</em></label><input id="student" name="student" autocomplete="off" required><div class="err" aria-live="polite"></div></div>
<div class="f"><label for="grade">Studying in class <em>*</em></label><select id="grade" name="grade" required><option value="">Choose class</option>''' + ''.join('<option>%s</option>' % g for g in GRADES) + '''</select><div class="err" aria-live="polite"></div></div>
<div class="f full"><label for="school">School</label><input id="school" name="school" autocomplete="off"><div class="err"></div></div>
<div class="f full"><span class="lbl">Tutoring for subject(s)</span><div class="chips" role="group" aria-label="Tutoring for subjects">''' + ''.join('<label><input type="checkbox" name="subjects" value="%s"%s>%s</label>' % (s, ' checked' if i == 0 else '', s) for i, s in enumerate(SUBJECTS)) + '''</div></div>
<div class="f"><label for="parent">Parent name <em>*</em></label><input id="parent" name="parent" autocomplete="name" required><div class="err" aria-live="polite"></div></div>
<div class="f"><label for="mobile">Contact mobile number <em>*</em></label><input id="mobile" name="mobile" type="tel" inputmode="tel" autocomplete="tel" placeholder="98765 43210" required><div class="err" aria-live="polite"></div></div>
<div class="f full"><label for="address">Home address</label><textarea id="address" name="address" rows="2" autocomplete="street-address"></textarea><div class="err" aria-live="polite"></div></div>
<div class="f full"><label for="message">Message</label><textarea id="message" name="message"></textarea></div>
</div>
<div class="cta-row" style="margin-top:20px"><button class="btn gold" type="submit">Prepare my enquiry</button></div>
<div class="done" id="done" aria-live="polite">
<h3>Your enquiry is ready to send</h3>
<p>Choose how to send it. WhatsApp or email will open with your details filled in.</p>
<pre id="summary"></pre>
<div class="cta-row"><a class="btn blue" id="waLink" href="''' + WA + '">' + ic('chat') + ''' Send on WhatsApp</a><a class="btn line" id="mailLink" href="mailto:''' + EMAIL + '">' + ic('mail') + ''' Send by email</a><button class="btn line" type="button" id="copyBtn">Copy enquiry</button><button class="btn line" type="button" id="resetBtn">Start over</button></div>
</div>
</form>

<div class="reach">
<article class="card"><div class="ico">''' + ic('phone') + '''</div><div><h3>Mobile</h3><p><a href="tel:''' + PHONE1_TEL + '">' + PHONE1 + '</a><br><a href="tel:' + PHONE2_TEL + '">' + PHONE2 + '''</a></p></div></article>
<article class="card"><div class="ico">''' + ic('chat') + '''</div><div><h3>WhatsApp</h3><p><a href="''' + WA + '">' + PHONE1 + '''</a></p></div></article>
<article class="card"><div class="ico">''' + ic('mail') + '''</div><div><h3>Email</h3><p><a href="mailto:''' + EMAIL + '">' + EMAIL + '''</a></p></div></article>
<article class="card"><div class="ico">''' + ic('pin') + '''</div><div><h3>Caliber Education address</h3><p>''' + ADDRESS + '''</p><a class="more" href="''' + MAPS + '''">Open in Google Maps</a></div></article>
<article class="card"><div class="ico">''' + ic('globe') + '''</div><div><h3>Website</h3><p><a href="https://www.calibereducation.in">www.calibereducation.in</a></p></div></article>
</div>
</div></section>'''

page('index.html', 'Caliber Education',
     'Home page of a mathematics coaching centre website for Grades 6 to 12, in royal blue and gold. Visitors see an animated exercise book where an equation is solved with gold ticks, the learning cycle, programmes and contact details. A tuition centre or coaching class landing page.',
     'Caliber Education, Pallikaranai / Medavakkam, Chennai: focused Mathematics coaching for CBSE Grades 6–12, IIT-JEE Foundation, Math Olympiad and Engineering Maths.', home)
page('about.html', 'About Caliber Education',
     'About page of a mathematics coaching centre website. It introduces the centre’s founder, its commitment to making learning simple, and four teaching principles, with animated stacking blocks and small drawn diagrams in royal blue and gold.',
     'About Caliber Education: led by Mrs. Levae Pushpa, a postgraduate in Engineering with over a decade of teaching experience.', about)
page('courses.html', 'Caliber courses',
     'Courses page of a mathematics coaching centre website. It lists programmes from Grade 6 to engineering maths, a grade-wise syllabus with tabs for Grades 7 to 12, and featured Olympiad and mental maths programmes, with an animated staircase picture.',
     'Mathematics programmes at Caliber Education: Grades 6–12 (CBSE), Engineering & Diploma maths, Maths Fluency Builder, Olympiad and IIT-JEE Foundation.', courses)
page('gallery.html', 'Caliber gallery',
     'Gallery page of a mathematics coaching centre website: a masonry grid of programme posters and grade syllabus sheets that open full size in a viewer, with filters.',
     'Posters and programme sheets from Caliber Education, Pallikaranai / Medavakkam.', gallery)
page('contact.html', 'Contact Caliber Education',
     'Contact page of a mathematics coaching centre website. Parents fill in an enquiry form for a student and send it by WhatsApp or email, and see phone numbers, email and the address, beside an animated map showing the way to the centre.',
     'Contact Caliber Education: +91 93448 47179, +91 80560 01503, caliber4edu@gmail.com, Pallikaranai / Medavakkam, Chennai 600100.', contact)
print('built')
