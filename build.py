#!/usr/bin/env python3
"""Generates the static pages. Run: python3 build.py"""
import pathlib
ROOT = pathlib.Path(__file__).parent
MAIL = "studio@yrif.fr"

def page(path, cls, title, desc, body, top=True, arrive=True, script=""):
    head_top = f'''<header class="top"><a class="mark" href="/">YRIF Studio</a><a href="/">Home</a></header>''' if top else ""
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#09090a">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/css/site.css">
</head>
<body class="{cls}{' arrive' if arrive else ''}">
{head_top}
<main>
{body}
</main>
<footer class="foot">
<span>© 2026 YRIF Studio</span><span class="dot">·</span>
<a href="mailto:{MAIL}">Contact · {MAIL}</a><span class="dot">·</span>
<a href="/legal/">Legal Notice</a>
</footer>{script}
</body>
</html>
'''
    out = ROOT / path / "index.html" if path else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)

# HOME
page("", "home", "YRIF Studio — Recording studio in Paris",
 "YRIF Studio: recording studios in Paris, plus a clothing brand, music, apps and books.",
 '''<div class="stage">
<div class="intro"><h1>YRIF Studio</h1><p>Recording studios in Paris.</p></div>
<a class="tile main" href="/studio/" data-world="studio"><span class="rec"><i></i>REC</span><span>Studio</span><small>Book a session</small></a>
<nav class="row" aria-label="Worlds">
<a class="tile" href="/brand/" data-world="brand"><span>Brand</span></a>
<a class="tile" href="/music/" data-world="music"><span>Music</span></a>
<a class="tile" href="/apps/" data-world="apps"><span>Apps</span></a>
<a class="tile" href="/books/" data-world="books"><span>Books</span></a>
</nav>
</div>''', top=False, arrive=False, script='\n<script src="/js/zoom.js" defer></script>')

# STUDIO
page("studio", "studio", "Studio — YRIF Studio",
 "Book a recording session in our studios in Paris, with a sound engineer, a composer and plenty of gear.",
 f'''<section class="world">
<div class="onair"><i></i>Paris</div>
<h1>Studio</h1>
<p class="lead">Book a session in our studios in <em>Paris</em>.</p>
<p class="body">Come record with a sound engineer and a composer by your side, and plenty of gear ready to use.</p>
<ul class="trio">
<li><b>Sound engineer</b><span>Recording with a pro at the desk.</span></li>
<li><b>Composer</b><span>Someone to build the music with you.</span></li>
<li><b>Gear</b><span>Plenty of equipment, ready to play.</span></li>
</ul>
<a class="cta" href="mailto:{MAIL}?subject=Studio%20session">Book a session →</a>
<p class="body">Or write to us: <a class="mail" href="mailto:{MAIL}">{MAIL}</a></p>
</section>''')

# BRAND
page("brand", "brand", "Brand — YRIF Studio",
 "YRIF Studio clothing brand. Coming very soon.",
 f'''<section class="world">
<h1>Brand</h1>
<div class="rule"></div>
<p class="lead">A clothing brand from YRIF Studio. Coming very soon.</p>
<div class="meta"><span>Paris</span><span>Brand inquiries: <a href="mailto:{MAIL}?subject=Brand">{MAIL}</a></span></div>
</section>''')

# MUSIC
page("music", "music", "Music — YRIF Studio",
 "Music from YRIF Studio. Coming soon.",
 '''<section class="world">
<div class="rings" aria-hidden="true"><i></i><i></i><i></i><b></b></div>
<h1>Music</h1>
<p class="lead">Music made at YRIF Studio.</p>
<p class="body">Nothing is out yet. The first releases are on their way.</p>
<span class="soon">Coming soon</span>
</section>''')

# APPS
page("apps", "apps", "Apps — YRIF Studio",
 "Apps made by YRIF Studio: Verse, a songwriting app for rappers on iPhone and Mac.",
 '''<section class="world">
<h1>Apps</h1>
<p class="lead">Tools for artists, made by YRIF Studio.</p>
<a class="app-card" href="/apps/verse/">
<div class="app-icon" aria-hidden="true">V</div>
<div><h2>Verse</h2><p>Songwriting for rappers. iPhone &amp; Mac.</p></div>
<span class="go">Coming soon →</span>
</a>
</section>''')

# VERSE
page("apps/verse", "verse", "Verse — Songwriting app for rappers",
 "Verse: a songwriting app for rappers on iPhone and Mac. Write your lyrics bar by bar, on the beat. Coming soon.",
 '''<section class="world">
<a class="crumb" href="/apps/">← Apps</a>
<h1>Verse</h1>
<p class="platforms">iPhone · Mac</p>
<p class="lead">Write your lyrics on the beat.</p>
<div class="bars" aria-hidden="true">
<div class="bar"><em>1</em><s></s></div><div class="bar loop"><em>2</em><s></s></div><div class="bar loop"><em>3</em><s></s></div><div class="bar"><em>4</em><s></s></div>
<span class="playhead"></span>
</div>
<p class="body">Verse is a songwriting app for rappers. Import a beat, Verse finds the bars, and you write your lyrics bar by bar, right on the beat.</p>
<p class="body">Loop a section, mix notes, keep versions, build albums and credits. Your audio is never altered.</p>
<ul class="features"><li>Bars detected</li><li>Bar-by-bar lyrics</li><li>Loops</li><li>Notes</li><li>Versions</li><li>Albums</li><li>Credits</li></ul>
<span class="soon">Coming soon to the App Store</span>
</section>''')

# BOOKS
page("books", "books", "Books — YRIF Studio",
 "Books from YRIF Studio. Coming soon.",
 '''<section class="world">
<div class="spines" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
<h1>Books</h1>
<p class="lead">Books published by YRIF Studio.</p>
<p class="body">Nothing is published yet. The first titles are on their way.</p>
<span class="soon">Coming soon</span>
</section>''')

# LEGAL
HOST_EN = "GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, United States"
page("legal", "legal", "Legal Notice — YRIF Studio",
 "Legal notice (mentions légales) of YRIF Studio.",
 f'''<section class="world">
<h1>Legal Notice</h1>
<h2>Publisher</h2>
<dl>
<dt>Company</dt><dd>YRIF STUDIO</dd>
<dt>Legal form</dt><dd>SASU (société par actions simplifiée unipersonnelle)</dd>
<dt>Share capital</dt><dd>500 €</dd>
<dt>Registered office</dt><dd>44 rue Constant Coquelin, 94400 Vitry-sur-Seine, France</dd>
<dt>SIREN</dt><dd>952 012 706</dd>
<dt>SIRET</dt><dd>952 012 706 00018</dd>
<dt>Registration</dt><dd>RCS Créteil 952 012 706</dd>
<dt>VAT number</dt><dd>FR06952012706</dd>
<dt>Publication director</dt><dd>Lucas Nunes, President</dd>
<dt>Contact</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd>
</dl>
<h2>Hosting</h2>
<dl><dt>Host</dt><dd>{HOST_EN}</dd></dl>
<h2>Privacy</h2>
<p>This site uses no cookies, no analytics and no tracking. No personal data is collected. If you email us, your message is only used to reply to you.</p>
<h2>Intellectual property</h2>
<p>All content on this site (texts, design, logos) belongs to YRIF STUDIO unless stated otherwise. Any reproduction without permission is prohibited.</p>
<hr>
<h2>Mentions légales (français)</h2>
<p>Éditeur : YRIF STUDIO, SASU au capital de 500 €, siège social 44 rue Constant Coquelin, 94400 Vitry-sur-Seine, France. SIREN 952 012 706 — SIRET 952 012 706 00018 — RCS Créteil 952 012 706 — TVA FR06952012706. Directeur de la publication : Lucas Nunes, président. Contact : <a href="mailto:{MAIL}">{MAIL}</a>.</p>
<p>Hébergeur : {HOST_EN.replace("United States","États-Unis")}.</p>
<p>Ce site n’utilise aucun cookie ni outil de mesure d’audience et ne collecte aucune donnée personnelle.</p>
</section>''')

# 404
page("404tmp", "legal", "Not found — YRIF Studio", "Page not found.",
 '''<section class="world"><h1>Not found</h1><p class="body">This page does not exist. <a href="/">Back home</a>.</p></section>''')
(ROOT / "404tmp" / "index.html").rename(ROOT / "404.html"); (ROOT / "404tmp").rmdir()
print("ok")
