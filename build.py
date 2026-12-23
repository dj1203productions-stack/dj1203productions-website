#!/usr/bin/env python3
"""Builds the DJ1203 Productions site: python3 build.py"""
import html

PHONE = "(219) 608-4119"; TEL = "2196084119"
EMAIL = "chris@dj1203productions.com"
YELP = "https://www.yelp.com/biz/oTMMmo0TyqCyp_4M7_vQAA"
SOCIAL = [("Facebook", "https://www.facebook.com/DJ1203Productions"), ("Instagram", "https://www.instagram.com/DJ1203Productions"),
          ("TikTok", "https://www.tiktok.com/@DJ1203Productions"), ("YouTube", "https://www.youtube.com/@DJ1203Productions"),
          ("X", "https://x.com/dj1203078"), ("Yelp", YELP), ("Linktree", "https://linktr.ee/dj1203productions")]
LABS = '<a href="https://dj1203labs.com" target="_blank" rel="noopener">DJ1203 Labs &#8599;</a>'
PAGES = [("index.html", "Home"), ("packages.html", "Packages & Pricing"), ("gallery.html", "Gallery"),
         ("about.html", "About"), ("book.html", "Book Now"), ("shop.html", "Shop")]

def ticks(items): return '<ul class="ticks">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def socials(): return '<div class="socials">' + "".join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in SOCIAL) + "</div>"

def shell(page, title, desc, body):
    top = "".join(f'<a class="tl{" on" if f==page else ""}" href="{f}">{n}</a>' for f, n in PAGES[1:4]+PAGES[5:6])
    drawer = "".join(f'<a href="{f}"{" class=on" if f==page else ""}>{n}</a>' for f, n in PAGES)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="https://dj1203productions.com/assets/photos/henderson-djing-wide.jpg"><meta property="og:type" content="website">
<link rel="icon" href="assets/favicon.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Oswald:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css?v=2"></head>
<body class="nojs">
<div class="promo" id="promo"><b>Free uplighting ($300 value)</b> with any package booked by Dec 31, 2026. <a href="book.html">Book now</a></div>
<header class="hdr"><div class="wrap">
<a class="brand" href="index.html" aria-label="DJ1203 Productions home"><img src="assets/logo-headphones.png" alt="DJ1203 Productions"></a>
<nav class="top">{top}<a class="btn sm tl" href="book.html">Book Now</a><button class="menu-btn" id="menuBtn" aria-label="Open menu"><i></i>Menu</button></nav>
</div></header>
<div class="scrim" id="scrim"></div>
<aside class="drawer" aria-label="Menu"><button class="x" id="closeBtn" aria-label="Close menu">&times;</button>
<img src="assets/logo-headphones.png" alt="" style="height:54px;margin-bottom:6px">
<h4>Explore</h4>{drawer}<a href="quote.html"{" class=on" if page=="quote.html" else ""}>Instant estimate</a>{LABS}
<h4>Info</h4><a href="faq.html">FAQ</a><a href="packages.html#policies">Travel &amp; policies</a><a href="book.html#agreement">Service agreement</a><a href="privacy.html">Privacy policy</a><a href="terms.html">Terms &amp; conditions</a>
<a class="btn" href="book.html">Check my date</a>
<p class="call">Call or text <a href="tel:{TEL}">{PHONE}</a></p></aside>
<main>{body}</main>
<footer><div class="wrap"><div class="cols">
<div><img src="assets/logo-headphones.png" alt="DJ1203 Productions" style="height:62px;margin-bottom:12px"><p>South Bend's hometown DJ. Pro sound, lighting and energy for weddings, school dances, parties and corporate events across South Bend, Fort Wayne and SW Michigan.</p>{socials()}</div>
<div><h5>Explore</h5>{"".join(f'<a href="{f}">{n}</a>' for f, n in PAGES)}<a href="quote.html">Instant estimate</a><a href="blog.html">Blog</a>{LABS}</div>
<div><h5>Info</h5><a href="faq.html">FAQ</a><a href="packages.html#policies">Travel &amp; policies</a><a href="book.html#agreement">Service agreement</a><a href="privacy.html">Privacy policy</a><a href="terms.html">Terms &amp; conditions</a></div>
<div class="contact"><h5>Contact</h5><a href="tel:{TEL}">{PHONE}</a><a href="mailto:{EMAIL}">{EMAIL}</a><p style="margin:8px 0 0">South Bend, Indiana<br>Closed Mon &middot; Tue&ndash;Thu 12 pm&ndash;12 am<br>Fri&ndash;Sat 11 am&ndash;12 am &middot; Sun 12&ndash;8 pm</p></div>
</div><div class="legal">&copy; 2026 DJ1203 Productions, LLC. All rights reserved. Fully insured.</div></div></footer>
<div class="lb" id="lb"><button aria-label="Close">&times;</button><img alt=""></div>
<script>
document.body.classList.remove('nojs');
var b=document.body;function nav(o){{b.classList.toggle('nav',o)}}
document.getElementById('menuBtn').onclick=function(){{nav(true)}};document.getElementById('closeBtn').onclick=function(){{nav(false)}};document.getElementById('scrim').onclick=function(){{nav(false)}};
document.addEventListener('keydown',function(e){{if(e.key==='Escape'){{nav(false);lb.classList.remove('on')}}}});
if(new Date()>new Date('2027-01-01T00:00:00'))document.getElementById('promo').innerHTML='Hometown Heroes &#127894;&#65039; <b>10% off</b> for military, first responders, nurses, teachers and truck drivers. <a href="about.html#heroes" style="color:#fff">Details &rarr;</a>';
var tabs=document.querySelectorAll('.tabs button');function show(id){{tabs.forEach(function(t){{t.classList.toggle('on',t.dataset.t===id);if(t.dataset.t===id)t.scrollIntoView({{block:'nearest',inline:'center'}})}});document.querySelectorAll('.panel').forEach(function(p){{p.classList.toggle('on',p.id===id)}})}}
tabs.forEach(function(t){{t.onclick=function(){{show(t.dataset.t);history.replaceState(null,'','#'+t.dataset.t);window.scrollTo({{top:document.querySelector('.tabs').offsetTop-70,behavior:'smooth'}})}}}});
if(tabs.length){{var h=location.hash.slice(1);show(document.getElementById(h)&&document.getElementById(h).classList.contains('panel')?h:tabs[0].dataset.t)}}
var lb=document.getElementById('lb');document.querySelectorAll('.gal a').forEach(function(a){{a.onclick=function(e){{e.preventDefault();lb.querySelector('img').src=a.href;lb.classList.add('on')}}}});lb.onclick=function(){{lb.classList.remove('on')}};
</script></body></html>"""

# ---------- HOME ----------
cards = [("Weddings", "From the first dance to last call. Packages from $1,200, or the whole day for one flat price.", "packages.html#weddings", "&#128141;"),
         ("School &amp; Youth", "Clean, radio-friendly dances for elementary through prom, church and youth events.", "packages.html#school", "&#127891;"),
         ("Parties &amp; Events", "Birthdays, holiday parties and get-togethers. Full DJ, sound and lighting from $600.", "packages.html#events", "&#127881;"),
         ("College", "Campus events, Greek life and formals with full production lighting.", "packages.html#college", "&#127979;"),
         ("Quincea&ntilde;eras", "Grand entrances, special dances and a party your family won't forget.", "packages.html#quince", "&#128081;"),
         ("Corporate", "Conferences, galas and company parties. Custom quotes based on your event.", "packages.html#corporate", "&#127970;")]
home = f"""
<section class="hero"><div class="reel" aria-hidden="true"><video class="bg on" autoplay muted playsinline preload="auto" poster="assets/video/henderson-castle.jpg"><source src="assets/video/henderson-castle.mp4" type="video/mp4"></video><video class="bg" muted playsinline preload="none" poster="assets/video/laser-show.jpg"><source src="assets/video/laser-show.mp4" type="video/mp4"></video><video class="bg" muted playsinline preload="none" poster="assets/video/beams-booth.jpg"><source src="assets/video/beams-booth.mp4" type="video/mp4"></video></div>
<div class="wrap">
<h1>The South Bend DJ who keeps the dance floor full</h1>
<p>Live DJ and MC, pro sound and lighting for weddings, school dances, parties and corporate events. Based in South Bend, playing Mishawaka, Elkhart, Fort Wayne and Southwest Michigan.</p>
<div class="cta"><a class="btn" href="book.html">Check my date</a><a class="btn ghost" href="packages.html">See packages</a></div>
<div class="hero-track"><span class="ht-label"><span class="eq" aria-hidden="true"><i></i><i></i><i></i></span>Hear the vibe: <b>Circuitry of the Night</b></span><iframe title="Circuitry of the Night by DJ1203 on SoundCloud" width="100%" height="20" scrolling="no" frameborder="no" allow="autoplay" src="https://w.soundcloud.com/player/?url=https%3A//soundcloud.com/dj1203pro/circuitry-of-the-night&color=%232bb3c9&inverse=true&auto_play=false&show_user=true"></iframe></div></div></section>

<section><div class="wrap"><p class="eyebrow">What we do</p><h2>Every kind of event</h2>
<div class="evlist">{"".join(f'<a class="ev" href="{u}"><b>{t}</b><span>{d}</span></a>' for t,d,u,i in cards)}</div></div></section>

<section class="alt"><div class="wrap split">
<div class="photo"><img src="assets/photos/chris-henderson-smile.jpg" alt="Chris of DJ1203 Productions smiling behind his DJ booth at Henderson Castle" style="aspect-ratio:4/5"></div>
<div><p class="eyebrow">Why DJ1203</p><h2>The full production, not just a playlist</h2>
<p class="muted">Every package comes with a live DJ/MC, two PA speakers, two subwoofers and a wireless mic. Step up to uplighting, lighting totems and moving heads that turn any room into a dance floor.</p>
{ticks(["Pro sound and lighting at every event", "Clean, radio-friendly music for school and youth events", "Fully insured. Certificates of insurance for your venue on request", "Hometown Heroes: 10% off for military, first responders, nurses, teachers and truck drivers"])}
<div class="cta"><a class="btn" href="packages.html">Compare packages</a></div></div></div></section>

<section><div class="wrap"><div style="display:flex;justify-content:space-between;align-items:end;gap:16px;flex-wrap:wrap"><div><p class="eyebrow">Recent events</p><h2 style="margin:0">From the booth</h2></div><a class="btn ghost sm" href="gallery.html">View gallery</a></div>
<div class="strip" style="margin-top:24px"><img src="assets/photos/halloween-dancefloor.jpg" alt="Dance floor at a Halloween party"><img src="assets/photos/banquet-hall-rig.jpg" alt="Full DJ and lighting setup in a banquet hall"><img src="assets/photos/moving-head-beam.jpg" alt="DJ1203 mixing with a moving head light beam"><img src="assets/photos/henderson-castle-night.jpg" alt="Henderson Castle at night"></div></div></section>

<section class="alt"><div class="wrap"><div style="display:flex;justify-content:space-between;align-items:end;gap:16px;flex-wrap:wrap"><div><p class="eyebrow">Reviews</p><h2 style="margin:0">What our clients say</h2><p class="muted" style="margin:6px 0 0">5.0 on Google &amp; Thumbtack</p></div><div class="cta" style="margin:0"><a class="btn ghost sm" href="https://www.google.com/maps/search/DJ1203+Productions+LLC" target="_blank" rel="noopener">Read all reviews</a><a class="btn sm" href="https://g.page/r/Cc7t5VHEp4EaEAI/review" target="_blank" rel="noopener">Review us on Google</a></div></div><div class="grid g2 reviews" style="margin-top:24px"><figure class="card review"><div class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div><blockquote>&ldquo;Up and coming but not for long&hellip; He&rsquo;s got a great setup with an awesome light show and is very receptive to what the hosts of the event and party goers want. We have used him a few times now and he easily matches the vibe we are going for. I would highly recommend DJ 1203 if you want to put on an epic event that everyone will surely remember!&rdquo;</blockquote><figcaption>Cecelia J. &middot; Google review</figcaption></figure><figure class="card review"><div class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div><blockquote>&ldquo;Chris is an excellent DJ and really fits his style into your needs. I needed a clean playlist for several teen events, and he not only accommodated but nailed it. He is punctual, passionate, and a great communicator. Would not hesitate to hire again.&rdquo;</blockquote><figcaption>Cynthia O. &middot; Google review</figcaption></figure><figure class="card review"><div class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div><blockquote>&ldquo;Played our store on 4 separate occasions now. Amazing. Customers love it.&rdquo;</blockquote><figcaption>Matt &middot; Google review</figcaption></figure><figure class="card review"><div class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div><blockquote>&ldquo;Super energetic and fun. Good song choices and everyone loved it!&rdquo;</blockquote><figcaption>Addie &middot; Google review</figcaption></figure><figure class="card review"><div class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div><blockquote>&ldquo;Chris and Kelli were so awesome to work with. Right from the start the communication was great. They brought great energy to the whole evening. The students thought they were great and fun. Highly recommend.&rdquo;</blockquote><figcaption>Laura H. &middot; Thumbtack review</figcaption></figure><figure class="card review"><div class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div><blockquote>&ldquo;I hired DJ1203 for a backyard party. He kept up with communication throughout and made the event so fun. We danced all night. Would recommend to anyone.&rdquo;</blockquote><figcaption>Kerri M. &middot; Thumbtack review</figcaption></figure></div><p class="muted" style="margin-top:18px;font-size:15px">Also rated 5.0 on <a href="https://www.thumbtack.com/in/south-bend/djs/dj1203-productions-llc/service/581611524776960008" target="_blank" rel="noopener">Thumbtack</a> and <a href="{YELP}" target="_blank" rel="noopener">Yelp</a>.</p></div></section>

<section class="alt"><div class="wrap" style="max-width:760px"><p class="eyebrow">Fueled by 1203</p><h2>From fuel trucks to the dance floor</h2>
<p class="muted">I&rsquo;ve hauled fuel since 2005. In January 2025, I walked into a Guitar Center and started DJing. The name DJ1203 comes from the 1203 on a gasoline tanker&rsquo;s hazmat placard, and it&rsquo;s the energy I bring to every event.</p>
<div class="cta"><a class="btn ghost" href="about.html">Read our story</a></div></div></section>

<section><div class="wrap"><p class="eyebrow">Where we play</p><h2>Serving South Bend and the surrounding area</h2>
<p class="muted">We bring our own sound and lighting to venues, schools, backyards and banquet halls in South Bend, Mishawaka, Elkhart, Goshen, Culver, North Liberty, New Carlisle, Fort Wayne, Kalamazoo and across Southwest Michigan. The first 25 miles from South Bend are free, and farther trips are quoted by distance. See <a href="packages.html#policies">travel &amp; policies</a>.</p></div></section>

<section class="band"><div class="wrap"><h2>Ready to lock in your date?</h2><p class="lead" style="margin:0 auto 24px">Tell us when, where and what kind of event, and we'll get back to you with availability and pricing.</p>
<a class="btn" href="book.html">Check my date</a> &nbsp; <a class="btn ghost" href="tel:{TEL}">Call {PHONE}</a></div></section>"""

# ---------- PACKAGES ----------
base = ["DJ/MC", "2 PA speakers", "2 subwoofers", "Wireless mic"]
simple = base + ["Simple lighting (Chauvet GigBAR or equivalent)"]
full = base + ["Full production lighting", "Wireless uplighting", "Totem towers", "2 moving head lights"]
choice = simple + ["Your choice of wireless uplighting <b>or</b> totem towers with 2 moving heads"]
def pkg(name, price, hrs, items, tag=None, cta="Check my date"):
    return f'<div class="card pkg{" feat" if tag else ""}">{f"<span class=tag>{tag}</span>" if tag else ""}<h3>{name}</h3><div class="price">{price}</div><div class="hrs">{hrs}</div>{ticks(items) if items else ""}<a class="btn ghost sm" href="book.html" style="margin-top:14px">{cta}</a></div>'
def rates(rows): return '<table class="rates">' + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in rows) + "</table>"
heroes = '<div class="note"><b>Hometown Heroes:</b> 10% off for military, first responders, nurses, teachers and truck drivers. One offer per booking, so you get whichever is worth more. <a href="about.html#heroes">Details</a></div>'
panels = [
 ("events", "Events", "Standard events", "Birthdays, holiday parties, family gatherings and more.",
  '<div class="grid g3">' + pkg("Standard Event", "$600", "Up to 3 hours", simple, "Starting point") + '</div>'),
 ("school", "School &amp; Youth", "School, church &amp; youth", "All school and youth events use clean, radio&#8209;friendly music.",
  '<div class="grid g3">' + pkg("Elementary", "$700", "Up to 3 hours", choice) + pkg("Church Dance", "$700", "Up to 3 hours", choice)
  + pkg("Middle School", "$1,000", "3 hours", full) + pkg("High School", "$1,300", "3 hours", full)
  + pkg("Prom / Homecoming (2 hours)", "$1,250", "2 hours", full) + pkg("Prom / Homecoming (4 hours)", "$1,500", "4 hours", full, "Most popular") + '</div>'),
 ("college", "College", "College events", "Every college package includes DJ/MC, 2 PA speakers, 2 subwoofers, wireless mic, full production lighting, wireless uplighting, totem towers and 2 moving head lights.",
  '<div class="grid g2">' + pkg("Small Campus &amp; Greek Life", "$1,300", "3 hours", full)
  + pkg("Campus Events &amp; Formals", "$1,500", "4 hours", full, "Most popular") + '</div>'),
 ("weddings", "Weddings", "Wedding packages", "From an intimate reception to the whole day, one flat price.",
  '<div class="grid g3">' + pkg("First Dance", "$1,200", "5 hours", simple) + pkg("Celebration", "$1,500", "6 hours", simple)
  + pkg("Signature", "$2,000", "6 hours", full, "Most popular")
  + pkg("Grand Affair", "$2,500", "Up to 10 hours, ceremony through last dance", base + ["Ceremony audio"] + full[4:], "Best value") + '</div>'),
 ("quince", "Quincea&ntilde;eras", "Quincea&ntilde;eras", "",
  '<div class="grid g2">' + pkg("Quincea&ntilde;era", "$1,300", "4 hours", ["Full DJ service", "2 PA speakers", "2 subwoofers", "Wireless mic", "Grand entrance music", "Special dances (father&ndash;daughter, court and more)"]) + '</div>'),
 ("corporate", "Corporate", "Corporate events", "",
  '<div class="grid g2">' + pkg("Corporate Events", "Custom quote", "Priced case by case", ["Custom quotes based on scope", "Conference sound &amp; mics", "Event lighting &amp; staging", "Send your date, hours, headcount and venue and we&rsquo;ll send your quote"], None, "Request a corporate quote") + '</div>'),
 ("addons", "Add-ons", "Add-ons &amp; upgrades", "Add to any package.",
  '<div class="grid g2"><div class="card"><h3>Upgrades</h3>' + rates([("Ceremony audio", "$300"), ("Uplighting package", "$300"), ("Big Room Sound (2 extra PA speakers and 2 extra subwoofers)", "$200"), ("Additional PA speaker", "$60 each / $100 pair"),
   ("Additional subwoofer", "$75 each / $125 pair"), ("Moving head light", "$75 each"), ("Outdoor tent rental", "$150")])
  + '</div><div class="card"><h3>Lighting, explained</h3>' + rates([("Simple lighting", "A Chauvet GigBAR or equivalent lighting bar"), ("Uplighting", "Wireless LED lights around the room that wash the walls in your colors"), ("Totem towers", "Aluminum truss columns that frame the DJ booth and dance floor"), ("Moving heads", "Lights that sweep beams across the dance floor")]) + '</div><div class="card"><h3>Totems &amp; lighting columns</h3><p>Clean, modern aluminum truss totems that frame your DJ booth and dance floor, with professional setup and teardown.</p>'
  + rates([("Single totem (static or color-changing wash)", "$150"), ("Pair of matching totems", "$275"), ("Moving head upgrade (beams, gobos, motion)", "+$75 per fixture")]) + '</div></div>'),
 ("policies", "Travel &amp; Policies", "Travel, time &amp; policies", "",
  '<div class="grid g2"><div class="card"><h3>&#128663; Travel &amp; mileage</h3>' + rates([("First 25 miles from ZIP 46628", "Free"), ("26&ndash;50 miles", "$150"), ("51&ndash;75 miles", "$300"), ("76&ndash;100 miles", "$450"), ("Over 100 miles", "Please call")]) + '<p style="margin-top:10px">Your travel fee includes a walkthrough visit to your venue before the event, plus event day.</p>'
  + '</div><div class="card"><h3>&#9201;&#65039; Overtime</h3>' + rates([("Extra hours before midnight", "$250/hr"), ("After midnight", "$300/hr")]) + '<p style="margin-top:10px">Billed in 30-minute increments. Must be approved by the client or day-of contact.</p></div>'
  + '<div class="card"><h3>&#129523; Load-in (stairs &amp; long carries)</h3>' + rates([("Stairs without elevator", "$50 per flight"), ("Carry 100&ndash;250 ft", "$75"), ("Carry 250&ndash;500 ft", "$150"), ("Carry 500+ ft", "$250 or quoted")]) + '<p style="margin-top:10px">Please tell us about stairs, elevators and the distance from unloading to setup when you book.</p></div>'
  + '<div class="card"><h3>&#127881; Holiday rates</h3>' + rates([("New Year&rsquo;s Eve, Christmas Day", "Double rate"), ("Christmas Eve, Thanksgiving, Fourth of July, Halloween", "+50%"), ("Memorial Day, Labor Day, St. Patrick&rsquo;s Day", "+25%")]) + '</div>'
  + '<div class="card"><h3>&#128197; Booking &amp; payment</h3>' + rates([("Retainer to lock your date", "50% (non-refundable)"), ("Balance due", "14 days before your event"), ("Late payment fee", "$25 per day"), ("Booked within 30 days of the event", "Full payment at signing; planning page done within 1 week"), ("Weddings &amp; quincea&ntilde;eras booked within 14 days", "$100 rush fee")]) + '<p style="margin-top:10px">Your quote and service agreement come first, and you pay the retainer when you sign.</p></div>'
  + '<div class="card"><h3>&#128179; Payment policy</h3><p>We don&rsquo;t accept any payment until your invoice is approved and the service agreement is signed by both parties. Please pay only the exact invoiced amount. Any overpayment is applied as a credit toward your event balance. We never refund overpayments by check, wire or gift card, and never send funds to a third party.</p></div>'
  + '<div class="card"><h3>&#128737;&#65039; Fully insured</h3><p>DJ1203 Productions, LLC carries general liability insurance. We&rsquo;re happy to send a Certificate of Insurance to you or your venue. Just ask at least 14 days before your event.</p></div></div>'),
]
packages = (f"""<div class="page-hero"><div class="wrap"><p class="eyebrow">Packages &amp; pricing</p><h1>Pick your party</h1><p class="lead">Clear, upfront pricing for every kind of event. Every package includes a live DJ/MC and pro sound. Tap a category to jump to it. Run by Chris and Kelli, and we bring 110% to every client.</p><div class="cta"><a class="btn" href="quote.html">Get an instant estimate</a></div></div></div>
<div class="wrap" style="padding-top:22px"><div class="note"><b>Every package includes</b> a live DJ/MC, 2 PA speakers, 2 subwoofers, a wireless mic, and setup and teardown. We&rsquo;re fully insured, and Hometown Heroes get 10% off.</div></div>
<div class="tabs"><div class="wrap">""" + "".join(f'<button data-t="{i}">{t}</button>' for i, t, *_ in panels) + "</div></div><div class=wrap>"
 + "".join(f'<div class="panel" id="{i}"><h2>{h}</h2>{f"<p class=lead>{d}</p>" if d else ""}<div style="margin-top:22px">{heroes if i in ("events","weddings","school") else ""}{c}</div>'
           f'<p class="muted" style="margin-top:26px">Want a quote for your date? <a href="book.html">Send your event details</a> or call <a href="tel:{TEL}">{PHONE}</a>.</p></div>' for i, t, h, d, c in panels)
 + "</div>"
 + """<section class="alt"><div class="wrap"><p class="eyebrow">Reviews</p><h2>What clients say</h2><p class="muted" style="margin:6px 0 0">5.0 on Google &amp; Thumbtack</p><div class="grid g3 reviews" style="margin-top:24px"><figure class="card review"><div class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div><blockquote>&ldquo;Chris is an excellent DJ and really fits his style into your needs. I needed a clean playlist for several teen events, and he not only accommodated but nailed it. He is punctual, passionate, and a great communicator.&rdquo;</blockquote><figcaption>Cynthia O. &middot; Google review</figcaption></figure><figure class="card review"><div class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div><blockquote>&ldquo;Chris and Kelli were so awesome to work with. Right from the start the communication was great. They brought great energy to the whole evening.&rdquo;</blockquote><figcaption>Laura H. &middot; Thumbtack review</figcaption></figure><figure class="card review"><div class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div><blockquote>&ldquo;Played our store on 4 separate occasions now. Amazing. Customers love it.&rdquo;</blockquote><figcaption>Matt &middot; Google review</figcaption></figure></div></div></section>"""
 + f"""<section class="band"><div class="wrap"><h2>Found your package?</h2><p class="lead" style="margin:0 auto 24px">Send us your date and we&rsquo;ll check availability and send your quote.</p><a class="btn" href="book.html">Check my date</a> &nbsp; <a class="btn ghost" href="tel:{TEL}">Call {PHONE}</a></div></section>""")

# ---------- GALLERY ----------
photos = [("henderson-djing-wide", "Henderson Castle, Kalamazoo"), ("halloween-dancefloor", "Halloween Bash"), ("booth-totems-moving-heads", "Totems and moving heads"),
          ("henderson-full-setup", "Full setup at Henderson Castle"), ("moving-head-beam", "Beams and fog"), ("banquet-hall-rig", "Banquet hall reception rig"),
          ("halloween-masked-dj", "Halloween behind the decks"), ("culver-dance-floor", "Culver dance floor"), ("culver-auditorium-night", "Culver auditorium at night"), ("chris-djing-bubbles", "Bubbles on the decks"),
          ("henderson-djing-pink", "Mixing at Henderson Castle"), ("case-lights-bw", "The DJ1203 road case"), ("booth-setup", "Pop-up booth setup"), ("henderson-castle-night", "Henderson Castle at night")]
gallery = f"""<div class="page-hero"><div class="wrap"><p class="eyebrow">Gallery</p><h1>Live from the booth</h1><p class="lead">Real setups from real events across South Bend and Michiana. Tap any photo to see it full size.</p></div></div>
<section style="padding-top:44px;padding-bottom:20px"><div class="wrap"><p class="eyebrow">In motion</p><h2>See the show</h2><div class="grid g2 vids" style="margin-top:20px"><figure><video autoplay muted loop playsinline preload="metadata" poster="assets/video/henderson-castle.jpg"><source src="assets/video/henderson-castle.mp4" type="video/mp4"></video><figcaption>Henderson Castle, Kalamazoo</figcaption></figure><figure><video autoplay muted loop playsinline preload="metadata" poster="assets/video/beams-booth.jpg"><source src="assets/video/beams-booth.mp4" type="video/mp4"></video><figcaption>Moving heads and lasers</figcaption></figure><figure><video autoplay muted loop playsinline preload="metadata" poster="assets/video/culver-night.jpg"><source src="assets/video/culver-night.mp4" type="video/mp4"></video><figcaption>Lighting up Culver</figcaption></figure><figure><video autoplay muted loop playsinline preload="metadata" poster="assets/video/halloween-booth.jpg"><source src="assets/video/halloween-booth.mp4" type="video/mp4"></video><figcaption>Halloween Bash</figcaption></figure></div></div></section>
<section style="padding-top:30px"><div class="wrap"><p class="eyebrow">Photos</p><div class="gal">{"".join(f'<a href="assets/photos/{f}.jpg"><img src="assets/photos/{f}.jpg" alt="{c}" loading="lazy"><span>{c}</span></a>' for f, c in photos)}</div></div></section>
<section class="alt"><div class="wrap"><p class="eyebrow">Event highlights</p><h2>Recent nights</h2><div class="grid g3" style="margin-top:22px">
<div class="card"><h3>Hunter Ice Fest 2026</h3><p>Dropped a quick set at Rumor Records during Hunter Ice Fest on January 17. Freezing outside, heat on the decks inside. Smooth mix, fun vibe, and a little mid-festival chaos to keep it interesting.</p></div>
<div class="card"><h3>Halloween Bash 2025</h3><p>Lights flashing, costumes everywhere, and the energy locked in all night. DJ1203 ran the soundtrack and kept the party moving from start to finish.</p></div>
<div class="card"><h3>Rumor Records, May 30, 2026</h3><p>Another clean session inside Rumor Records: tight mix, crisp timing and a solid atmosphere, with the sound dialed in and the flow kept right.</p></div>
</div><p class="muted" style="margin-top:22px">More clips on <a href="https://www.tiktok.com/@DJ1203Productions" target="_blank" rel="noopener">TikTok</a>, <a href="https://www.instagram.com/DJ1203Productions" target="_blank" rel="noopener">Instagram</a> and <a href="https://www.youtube.com/@DJ1203Productions" target="_blank" rel="noopener">YouTube</a>.</p></div></section>"""

# ---------- ABOUT ----------
about = f"""<div class="page-hero"><div class="wrap"><p class="eyebrow">About DJ1203</p><h1>South Bend&rsquo;s hometown DJ</h1><p class="lead">Built on hard work and honoring the people who keep our community running.</p></div></div>
<section><div class="wrap split"><div><h2>The story behind DJ1203</h2>
<p class="muted">In January 2025, I walked into my local Guitar Center on a whim to look at DJ gear. I&rsquo;d always been drawn to DJing. I just never chased it. That day, I started.</p>
<p class="muted">What began as a hobby quickly became a plan to build a DJ business, and I treated it like one. About seven months in, I went live on TikTok to learn in front of people and build a following.</p>
<p class="muted">My real background is trucking. I&rsquo;ve driven commercially since 1998 and hauled fuel locally since 2005. Trucking taught me to show up on time and take care of the people counting on me, and that&rsquo;s how I run DJ1203 Productions.</p>
<p class="muted">The name comes from the 1203 on the hazmat placard you see on tanker trucks. It&rsquo;s the number for gasoline. Fuel is what I&rsquo;ve hauled for years, and it&rsquo;s the energy I bring to every dance floor.</p>
<p class="muted">My style is open format with a high-energy EDM edge. After everything is said and done, I want a full dance floor and people having a blast.</p>
<p class="muted"><b>Yes, I came to DJing later than most. Don&rsquo;t count me out.</b></p></div>
<div class="photo"><img src="assets/photos/chris-kelli-booth.jpg" alt="Chris and Kelli of DJ1203 Productions in front of their lit booth and totems" style="aspect-ratio:4/5"></div></div></section>
<section class="alt"><div class="wrap split"><div class="photo"><img src="assets/photos/chris-kelli-cubs-booth.jpg" alt="Kelli and Chris behind the DJ1203 booth at an event" loading="lazy" style="aspect-ratio:4/3;object-fit:cover"></div>
<div><p class="eyebrow">Meet Kelli</p><h2>Kelli, my right hand</h2>
<p class="muted">Kelli is our event coordinator and the heart of DJ1203 Productions. While I&rsquo;m behind the decks, she keeps everything running smoothly in the background with you.</p>
<p class="muted">She sits in on our wedding interviews and helps with planning, so you&rsquo;re never guessing about the details. Her love of 80s through today&rsquo;s pop, country and hip hop means everyone feels heard, even when your guests want a little of everything.</p></div></div></section>
<section><div class="wrap" style="max-width:760px"><h2>Our promise</h2>
<p class="muted">We bring 110% to every client. We want your experience with us to be positive and memorable.</p>
{ticks(["Weddings, quincea&ntilde;eras, school and church dances, college, corporate and private parties", "Clean, radio-friendly sets for school and youth events", "DJ1203 Productions, LLC: fully insured, with COIs for your venue"])}
<div class="cta"><a class="btn" href="book.html">Check my date</a></div></div></section>
<section class="alt"><div class="wrap split"><div class="photo"><img src="assets/photos/booth-setup.jpg" alt="DJ1203 booth with the neon placard banner" style="aspect-ratio:4/5"></div>
<div><p class="eyebrow" id="heroes">Hometown Heroes</p><h2>Thank you for what you do</h2><p class="muted">We proudly offer 10% off any base package to the people who keep our communities running:</p>
{ticks(["Active-duty and retired military, Guard and Reserve", "First responders: police, fire and EMS", "Nurses", "Teachers", "Truck drivers"])}
<p class="muted" style="margin-top:14px">Just show a valid ID or proof of service when you book, such as a Military ID, DD&#8209;214, department or employer ID, school ID or CDL. Applies to personal events. One offer per booking: it can&rsquo;t be combined with other promotions, such as the free uplighting offer, and you get whichever is worth more.</p>
<div class="cta"><a class="btn" href="book.html">Book with your discount</a></div></div></div></section>"""

# ---------- BOOK ----------
agreement = [
 ("&#128204; Client responsibilities", ["Provide all final event details at least 30 days before the event.", "Maintain a safe, secure and suitable venue.", "Minimum setup space: 8 ft &times; 6 ft.", "Guests and vendors may not touch DJ equipment.", "Let us know about any venue restrictions.", "Start/end time changes must be requested in writing at least 14 days before the event. Later changes depend on availability and may incur fees.", "If the event starts late for reasons outside our control, the end time stays the same unless overtime is approved."]),
 ("&#127911; Services provided", ["Professional DJ &amp; MC services, sound, lighting and any selected add-ons. Setup and teardown are included."]),
 ("&#128176; Payments &amp; retainer", ["A 50% non-refundable retainer is due at signing to book your date.", "The remaining balance is due 14 days before the event.", "Late payments incur a $25/day fee.", "Accepted payment methods: PayPal and credit/debit card."]),
 ("&#9200; Extra time &amp; overtime", ["Extra hours: $250/hr until midnight, $300/hr after midnight, billed in 30-minute increments.", "Overtime must be approved by the Client or the named Day-of Contact before the scheduled end time. Requests from guests or other vendors are not accepted without that approval.", "Overtime is due the night of the event and depends on venue rules and DJ availability."]),
 ("&#128663; Travel &amp; mileage", ["0&ndash;25 miles: included", "26&ndash;50 miles: +$150", "51&ndash;75 miles: +$300", "76&ndash;100 miles: +$450", "100+ miles: call for a quote", "Overnight/long-distance events: client provides hotel (3-star minimum), parking and transportation; travel day fee $300/day; DJ meals up to $75/day; equipment transport fee $150 if flying."]),
 ("&#9889; Setup, power &amp; venue", ["Typical setup: 90 minutes (standard events); 2 hours (weddings and full-production events). Teardown: 60 minutes.", "The setup area must be cleared, clean and on a flat, stable surface before we arrive. Delays over 15 minutes may reduce performance time.", "Power: two dedicated 15-amp circuits within 25 feet of the DJ area, not shared with other vendors.", "Outdoor events: full overhead shelter, sidewalls if needed, dry level ground and a backup indoor plan (or add our Outdoor Tent Rental, $150).", "Load-in fees: stairs without elevator $50/flight; carries of 100&ndash;250 ft $75, 250&ndash;500 ft $150, 500+ ft $250. Please disclose stairs and carry distance at booking."]),
 ("&#127782;&#65039; Weather &amp; emergencies", ["We may pause, stop or move equipment if rain, high wind, lightning, extreme heat/cold or power loss puts people or equipment at risk.", "If the event is shortened or stopped for reasons outside our control, the full contracted fee is still due.", "If you move the event to a new date for these reasons, we&rsquo;ll try to accommodate it, subject to availability."]),
 ("&#9749; Breaks, food &amp; beverage", ["The DJ may take brief restroom/hydration breaks; music continues at all times.", "For events of 4+ hours, longer breaks may occur during natural pauses.", "Client provides water and non-alcoholic beverages.", "For events of 5+ hours, client provides a meal or allows the DJ to bring food.", "The DJ will not consume alcohol."]),
 ("&#127925; Music requests", ["Requests must be submitted 14 days before the event.", "The DJ may refuse explicit or unsafe music."]),
 ("&#128683; Cancellation &amp; rescheduling", ["The retainer is non-refundable.", "Cancellations within 30 days require full payment of the balance.", "Rescheduling must be in writing and is subject to availability.", "Rescheduling within 30 days: $100 fee.", "If the DJ cancels, all payments are refunded."]),
 ("&#128737;&#65039; Liability &amp; insurance", ["Client holds DJ1203 Productions harmless for claims arising from guests, venue issues, weather or circumstances beyond our control.", "DJ1203 Productions carries general liability insurance and will provide a Certificate of Insurance on request. Please request it at least 14 days before the event."]),
 ("&#128274; Safety, security &amp; conduct", ["Client must maintain adequate security before, during and after the event.", "Client is responsible for theft, vandalism or damage caused by guests, attendees or venue staff, including dropped microphones.", "If threats, violence or unsafe conditions occur, the DJ may stop immediately and will allow up to 30 minutes for resolution before deciding whether to resume.", "Client remains responsible for full payment and any damages."]),
 ("&#128084; DJ dress code", ["Weddings &amp; formal: dress pants, dress shoes, button-down shirt; optional tie/blazer.", "Corporate: business-casual or business-professional.", "School / youth / casual: clean, professional casual; branded apparel allowed.", "Outdoor: weather-appropriate clothing."]),
 ("&#127894;&#65039; Hometown Heroes discount", ["10% off any base package for active or retired military, police, fire, EMS, nurses, teachers and truck drivers. Just show a valid ID or proof of service when you book. We don&rsquo;t copy, save or keep your ID or any of its details. It can&rsquo;t be combined with other promotions, such as free uplighting. You get whichever is worth more."]),
 ("&#128248; Media release", ["Clients choose whether DJ1203 Productions may use photos or video clips from the event for promotional purposes."]),
 ("&#128394;&#65039; Full contract &amp; signatures", ["The full contract comes with your quote. It must be signed along with the retainer to officially secure your event date.", "If the client is under 18, a parent or legal guardian must also sign and accepts responsibility for payment and all obligations."]),
]
acc = "".join(f'<details class="acc"><summary>{t}</summary><div class="b"><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div></details>' for t, items in agreement)
book = f"""<div class="page-hero"><div class="wrap"><p class="eyebrow">Book now</p><h1>Let&rsquo;s check your date</h1><p class="lead">Tell us when, where, what kind of event and how long it runs, and we&rsquo;ll get back to you with availability and pricing.</p></div></div>
<section style="padding-top:44px"><div class="wrap split" style="align-items:start">
<div><h2 style="font-size:28px">Event details &amp; booking request</h2><div class="card qhand" id="estimate" hidden><h3>Your estimate</h3><p class="muted">Paste this into the notes on the form below so we see exactly what you picked.</p><pre id="est-text"></pre><button type="button" class="btn sm" id="est-copy">Copy my estimate</button> <span class="qsub" id="est-msg" aria-live="polite"></span></div>
<script>(function(){{var t;try{{t=sessionStorage.getItem('dj1203-estimate')}}catch(e){{}}if(!t)return;var b=document.getElementById('estimate');document.getElementById('est-text').textContent=t;b.hidden=false;document.getElementById('est-copy').onclick=function(){{var m=document.getElementById('est-msg');function ok(){{m.textContent='Copied'}}if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(ok,function(){{m.textContent='Select the text above to copy it'}});else m.textContent='Select the text above to copy it'}}}})();</script><div class="embed"><script src="https://empdj.com/embed.js" defer></script><div data-empdj-form="18a31e40-cfb5-49a4-8c3c-1fb376161943"></div></div></div>
<div><div class="card contact"><h3>Prefer to talk?</h3><p style="margin-bottom:12px">Call or text anytime. We answer Tuesday through Thursday 12 pm to 12 am, Friday and Saturday 11 am to 12 am, and Sunday 12 pm to 8 pm. Closed Mondays.</p>
<p style="font-size:22px;font-family:Oswald,sans-serif;margin:0"><a href="tel:{TEL}">{PHONE}</a></p><p style="margin:8px 0 0"><a href="mailto:{EMAIL}">{EMAIL}</a></p>{socials()}</div>
<div class="card" style="margin-top:16px"><h3>How booking works</h3>{ticks(["Send your event details", "Get your quote and service agreement", "Sign and pay a 50% retainer to lock your date", "Balance due 14 days before the event"])}</div></div></div></section>
<section class="alt" id="agreement"><div class="wrap" style="max-width:900px"><p class="eyebrow">Before you book</p><h2>Service agreement summary</h2><p class="muted">This is a summary of the DJ1203 Productions, LLC service agreement. The full contract comes with your quote and must be signed, along with the retainer, to confirm your event. Tap a section to open it.</p>{acc}</div></section>"""

# ---------- SHOP ----------
shop = """<div class="page-hero"><div class="wrap"><h1>DJ1203 merch</h1><p class="lead">Hats, hoodies, a beanie and a heavyweight tee with the DJ1203 logo. Made to order and shipped to your door.</p></div></div>
<section class="store" style="padding-top:36px"><div class="wrap"><div class="embed"><div id="my-store-137282256"></div>
<script>window.ec=window.ec||{};ec.storefront=ec.storefront||{};ec.storefront.product_list_show_sort_viewas_options=false;ec.config=ec.config||{};ec.config.chameleon=ec.config.chameleon||{};ec.config.chameleon.colors={'color-background':'#06070b','color-foreground':'#e8edf3','color-link':'#2bb3c9','color-button':'#2bb3c9','color-price':'#ffffff'};ec.config.chameleon.font={'font-family':'Inter,system-ui,sans-serif'};</script>
<script data-cfasync="false" type="text/javascript" src="https://app.ecwid.com/script.js?137282256&data_platform=code" charset="utf-8"></script>
<script type="text/javascript">xProductBrowser("categoriesPerRow=3","views=grid(20,3) list(60) table(60)","categoryView=grid","searchView=list","id=my-store-137282256");</script></div></div></section>"""

# ---------- PRIVACY / TERMS ----------
privacy = """<div class="page-hero"><div class="wrap"><h1>Privacy policy</h1><p class="muted">Last updated: November 2026</p></div></div><section><div class="wrap prose">
<p>DJ1203 Productions, LLC respects your privacy. This policy explains what information we collect through this website and how we use it.</p>
<h2>Information we collect</h2><p>When you fill out our booking request form, we collect your name, email, phone number, event details and any files you choose to attach. This website loads fonts from Google Fonts, and our booking form and store are provided by EMP DJ and Ecwid, which may collect basic visit data such as your IP address and browser type.</p>
<h2>How we use it</h2><p>We use your information only to answer your inquiry, plan and book your event, send quotes, invoices and agreements, and stay in touch about your event.</p>
<h2>Payments</h2><p>Payments are handled by secure third-party processors such as PayPal. We never see or store your full card or bank details.</p>
<h2>Sharing</h2><p>We do not sell, rent or trade your information. We only share what&rsquo;s needed with trusted partners helping with your event (for example, a backup DJ or your venue), or when required by law.</p>
<h2>Text messages</h2><p>If you give us your phone number, we may text you about your event. Reply STOP at any time to opt out.</p>
<h2>Keeping it safe</h2><p>We take reasonable steps to protect your information and keep it only as long as needed for your event and our business records.</p>
<h2>Questions</h2><p>Contact us at <a href="mailto:chris@dj1203productions.com">chris@dj1203productions.com</a> with any questions or to ask that we update or delete your information.</p></div></section>"""
terms = """<div class="page-hero"><div class="wrap"><h1>Terms &amp; conditions</h1><p class="muted">Last updated: November 2026</p></div></div><section><div class="wrap prose">
<h2>Service agreement</h2><p>Approving an estimate means you agree to the services, details and payment terms it lists. Every booking is confirmed by a signed service agreement; see the <a href="book.html#agreement">service agreement summary</a> for the key terms.</p>
<h2>Payments</h2><p>Please review your invoice before approving it. Payment is accepted by PayPal or other approved methods. Retainers are non-refundable, and the final balance is due before your event begins (14 days before, per the service agreement). We don&rsquo;t accept any payment until the invoice is approved and the agreement is signed by both parties.</p>
<h2>Event requirements</h2><p>The client provides a safe setup area and adequate electrical power, and the venue must support professional audio and lighting.</p>
<h2>Liability</h2><p>DJ1203 Productions is not responsible for damage caused by venue conditions, guest behavior or outside factors.</p>
<h2>Cancellations &amp; changes</h2><p>Please communicate changes promptly. Rescheduling depends on availability, and payments and retainers may be non-refundable depending on the situation.</p>
<h2>Media &amp; content</h2><p>Mixes, videos, photos and branded content created by DJ1203 Productions belong to DJ1203 Productions, LLC.</p>
<h2>Website</h2><p>Prices and packages on this website may change. Your signed agreement sets the price for your event.</p>
<h2>Contact</h2><p>Reach us by phone at <a href="tel:2196084119">(219) 608-4119</a>, by email at <a href="mailto:chris@dj1203productions.com">chris@dj1203productions.com</a>, or through this website.</p></div></section>"""


FAQ = [
 ("How far do you travel, and what does it cost?", "We&rsquo;re based in South Bend (ZIP 46628). The first 25 miles are free. 26&ndash;50 miles is $150, 51&ndash;75 miles is $300 and 76&ndash;100 miles is $450. Over 100 miles, give us a call and we&rsquo;ll quote it."),
 ("Do you visit the venue before the event?", "In most cases, yes, and it&rsquo;s included in your travel fee no matter where your venue is. Our first trip is a walkthrough with you to learn the layout, where we set up, and where we load in and out. The second trip is the event day itself."),
 ("Can we send song requests and a do-not-play list?", "Absolutely. Once you book, you get your own online planning page where you can add must-play songs, mark songs you don&rsquo;t want played and adjust your timeline anytime. It works great for weddings. Please have planning-page requests in at least 14 days before the event."),
 ("Do you take song requests during the event?", "Yes! Guests can come up and request songs during the event. Our rule of thumb: if it matches the current vibe on the dance floor, we&rsquo;ll work it in."),
 ("Can you keep the music clean?", "Yes. On any client&rsquo;s request, we play clean, non-suggestive music all night. We&rsquo;ve played church events and school events, so we know how to keep the party fun and family-friendly."),
 ("Do you MC the event too?", "Yes. Every package includes a live DJ and MC, from grand entrances and introductions to toasts and announcements. Before your event, we sit down with you to plan the MC side so it&rsquo;s tailored exactly to how you want it, whether that&rsquo;s high-energy and fun or low-key and classy."),
 ("Do you bring lighting, and can it match our colors?", "Yes. We bring full production lighting, all DMX-controlled and run through SoundSwitch, so the lights move in sync with the music. Uplighting can be set to your color theme to match your decor. See the packages page for what each package includes."),
 ("Do you do outdoor events?", "Yes. For outdoor events, we need overhead shelter for the DJ setup on dry, level ground. If you don&rsquo;t have one, you can rent our tent for $150. We also need two dedicated 15-amp circuits within 25 feet of the DJ area, and we recommend a backup indoor plan in case of bad weather."),
 ("How early do you set up?", "For weddings and quincea&ntilde;eras, we arrive about two hours before the event starts. For everything else, it&rsquo;s usually about 90 minutes. Setup and teardown are on us and never count against your package. Your package hours are all performance time, so a 6-hour wedding is really closer to 9 hours of our time, and you only pay for the 6."),
 ("What&rsquo;s your cancellation policy?", "Your 50% retainer locks your date and is non-refundable. If you cancel within 30 days of the event, the full balance is still due. Need to move your date instead? Rescheduling is subject to availability and must be in writing, with a $100 fee if it&rsquo;s within 30 days of the event. If we ever have to cancel, you get every payment back."),
 ("Can we keep the party going longer?", "Yes, as long as the venue allows it and we&rsquo;re available. Extra time is $250 an hour before midnight and $300 an hour after midnight, billed in 30-minute increments. The client or your day-of contact just needs to approve it before the scheduled end time, and overtime is paid that night."),
 ("Do you offer fog, a photo booth or other extras?", "We offer fog and haze to make the lighting really pop, wherever your venue allows it. Some venues have smoke detectors or rules about haze, so we&rsquo;ll check with them first. For photo booths, we work with trusted outside vendors and can help connect you with one."),
 ("What if something breaks during the event?", "We bring backups to every event: spare DJ controllers and mixers, spare audio gear, a spare computer and backup hard drives with our whole music library. If anything fails, we swap it out and the music keeps going."),
 ("How far ahead should we book?", "For weddings, we recommend about six months out. Booking later is fine too, as long as your date is open. Popular dates fill up, so the sooner you check, the better."),
 ("Can we book last minute?", "Yes, if your date is open. If you book within 30 days of your event, the full amount is due when you sign, and we&rsquo;ll ask you to finish your planning page within a week. Weddings and quincea&ntilde;eras booked within 14 days have a $100 rush fee to cover the faster planning."),
 ("Are you insured?", "Yes. DJ1203 Productions, LLC carries general liability insurance, and we&rsquo;re happy to send a Certificate of Insurance to you or your venue. Just ask at least 14 days before your event."),
 ("How do we lock in our date?", "Send us your event details, and we&rsquo;ll send your quote and service agreement. Your date is reserved once the agreement is signed and the 50% retainer is paid. The balance is due 14 days before the event."),
]
faq_html = '<section id="faq"><div class="wrap" style="max-width:900px"><p class="eyebrow">FAQ</p><h2>Questions we get a lot</h2>' + "".join(f'<details class="acc"><summary>{q}</summary><div class="b"><p>{a}</p></div></details>' for q, a in FAQ) + '</div></section>'
faq_page = '<div class="page-hero"><div class="wrap"><h1>Questions we get a lot</h1><p class="lead">Travel, setup, music, lighting, timing and booking. Still wondering about something? Call or text <a href="tel:2196084119">(219) 608-4119</a>.</p></div></div>' + faq_html.replace('<section id="faq">','<section id="faq" style="padding-top:36px">').replace('<h2>Questions we get a lot</h2>','')
home = home.replace('<a class="btn" href="book.html">Check my date</a> &nbsp; <a class="btn ghost" href="tel:{TEL}">Call {PHONE}</a></div></section>'.replace('{TEL}',TEL).replace('{PHONE}',PHONE), '<a class="btn" href="book.html">Check my date</a> &nbsp; <a class="btn ghost" href="tel:'+TEL+'">Call '+PHONE+'</a><p class="faqlink">Questions first? <a href="faq.html">Read the FAQ</a></p></div></section>', 1)

# ---------- BLOG ----------
POSTS = [("blog-prom-dj-planning-guide.html", "Planning prom? How to keep the dance floor full all night", "December 2026",
  "A prom DJ&rsquo;s answers to the questions committees ask most: keeping students dancing, keeping the music clean, when to book, lighting that matches your theme, and song requests.",
  """<p class="lead">Every prom committee I talk to has the same worry. They&rsquo;ve seen a DJ stand behind a laptop and hit play while half the class sits on their phones. Nobody wants that for their prom. So here are straight answers to the questions committees and advisors ask me most, from someone who&rsquo;d rather be the reason nobody leaves the floor.</p>
<div class="photo" style="margin:26px 0"><img src="assets/photos/culver-dance-floor.jpg" alt="Students dancing under purple lighting at a school dance DJed by DJ1203 Productions" style="aspect-ratio:16/9;object-fit:cover"></div>
<h2>How do you keep students on the dance floor?</h2>
<p>I bring a club atmosphere to every event I play, prom included. I&rsquo;m high energy and positive, and I just want people to have fun. That&rsquo;s the most important thing to me. But energy alone doesn&rsquo;t keep a floor full. The real job is reading the room: watching the crowd, matching the music to the energy, and knowing when to bring it up or bring it down.</p>
<h2>Will the music be clean and school-appropriate?</h2>
<p>Yes. I screen every song before it goes in my playlist, and not just for language. I also screen for anything suggestive. Advisors and principals can relax, and students still get the songs they actually want to hear, just the clean versions.</p>
<h2>Can students request songs?</h2>
<p>Absolutely, and we encourage it. For a dance at Culver Academies this year, the organizer set up a shared Spotify playlist and every student could add songs to it. We went through the whole list, made sure everything was appropriate and non-suggestive, then played it for them that night. Students felt like it was their dance, because it was.</p>
<p>Requests at the booth are welcome too. My one rule, at any event: your request needs to match the vibe of what&rsquo;s playing right now. That keeps a random curveball from killing a packed dance floor, and it keeps the night moving.</p>
<div class="photo" style="margin:26px 0"><img src="assets/photos/booth-totems-moving-heads.jpg" alt="DJ1203 Productions booth with lit totem towers and moving head lights" style="aspect-ratio:16/9;object-fit:cover"></div>
<h2>What does the lighting add, and can it match our theme?</h2>
<p>Our prom package comes with full production lighting: totem towers, moving heads and uplighting, all run over DMX. I use software called SoundSwitch to script light shows to every song in the playlist, so the lights hit with the music instead of just flashing in the background. It adds a whole new level to music that&rsquo;s already great.</p>
<p>And yes, we can match the colors to your prom theme. Tell us your colors and the lighting follows them all night.</p>
<h2>How far ahead should we book a prom DJ?</h2>
<p>My advice is to start at least six months out. Prom season dates go fast, and booking early gives you time to plan the music, the theme and the timeline without rushing.</p>
<h2>What does the DJ need from the committee?</h2>
<p>A few details make the night run smooth. Here&rsquo;s the checklist I go through with every school:</p>
<ul class="ticks"><li>The venue: a high school gym, a banquet hall or an event space.</li><li>The layout, so we know where the DJ booth and dance floor go.</li><li>Load-in and load-out times: how early we can arrive and how late we can stay.</li><li>Any sound restrictions, like decibel limits.</li><li>Your theme colors, for the lighting.</li><li>Your song list or shared playlist, if students are adding requests.</li></ul>
<p>We also offer a walkthrough of the venue before the event, so nothing is a surprise on the night.</p>
<h2>Planning prom in South Bend or anywhere in Michiana?</h2>
<p>We DJ proms, homecomings and school dances across northern Indiana and southwest Michigan. See our <a href="packages.html">packages</a> for prom pricing, or <a href="book.html">check your date</a> and we&rsquo;ll get back to you with availability.</p>"""),
 ("blog-henderson-castle-kalamazoo.html", "Henderson Castle, Kalamazoo: DJing a historic castle", "December 2026",
  "What it&rsquo;s like to bring full DJ sound and lighting into Henderson Castle in Kalamazoo, and what to know if you&rsquo;re planning an event there.",
  """<p class="lead">Some venues just do half the work for you. Henderson Castle in Kalamazoo is one of them: chandeliers, carved wood and old-world rooms full of character. When the lights come up and the dance floor fills, it feels like a party in a movie.</p>
<div class="photo" style="margin:26px 0"><img src="assets/photos/henderson-djing-wide.jpg" alt="DJ1203 Productions DJ booth set up inside Henderson Castle in Kalamazoo" style="aspect-ratio:16/9;object-fit:cover"></div>
<h2>Why we love playing Henderson Castle</h2>
<p>Historic venues have character you can&rsquo;t fake. The rooms at Henderson Castle are full of detail, so lighting matters more than usual. Warm uplighting on the walls brings out the woodwork, and moving heads and beams make the dance floor pop without fighting the room. We run all of our lighting through SoundSwitch, so it moves with the music all night.</p>
<div class="photo" style="margin:26px 0"><img src="assets/photos/henderson-djing-pink.jpg" alt="Mixing under pink lighting at Henderson Castle" style="aspect-ratio:16/9;object-fit:cover"></div>
<h2>Planning a party or wedding at Henderson Castle?</h2>
<p>A few things we&rsquo;d tell any client booking a historic venue like this:</p>
<ul class="ticks"><li>Book a walkthrough. We visit the venue with you before your event to learn the layout, where we set up, and where we load in and out. It&rsquo;s included in your travel fee.</li><li>Think about the room. Older buildings have smaller rooms and sound that carries differently, so we set the speakers and volume to fill the space without overpowering your guests.</li><li>Ask about fog and haze. Some historic venues limit them because of smoke detectors, so we always check first.</li><li>Pick a color theme. Uplighting can match your decor and makes photos look incredible against the woodwork.</li></ul>
<div class="photo" style="margin:26px 0"><img src="assets/photos/henderson-castle-night.jpg" alt="Henderson Castle in Kalamazoo lit up at night" style="aspect-ratio:16/9;object-fit:cover"></div>
<h2>Getting to Kalamazoo</h2>
<p>We&rsquo;re based in South Bend, about 70 miles from Kalamazoo, so the travel fee is $300, and that covers your venue walkthrough too. See our <a href="dj-kalamazoo.html">Kalamazoo DJ page</a> for more, or check out the <a href="gallery.html">gallery</a> for more photos and video from Henderson Castle.</p>
<p><b>Planning an event at Henderson Castle or anywhere in Southwest Michigan?</b> <a href="book.html">Check your date</a> and we&rsquo;ll get back to you with availability and a quote.</p>""")]
def post_page(title, date, body):
    return f"""<div class="page-hero"><div class="wrap" style="max-width:860px"><p class="eyebrow"><a href="blog.html">Blog</a> &middot; {date}</p><h1>{title}</h1></div></div>
<section><div class="wrap prose" style="max-width:860px">{body}</div></section>
<section class="band"><div class="wrap"><h2>Ready to lock in your date?</h2><p class="lead" style="margin:0 auto 24px">Tell us when, where and what kind of event.</p><a class="btn" href="book.html">Check my date</a> &nbsp; <a class="btn ghost" href="tel:{TEL}">Call {PHONE}</a></div></section>"""
blog = """<div class="page-hero"><div class="wrap"><p class="eyebrow">Blog</p><h1>From the booth</h1><p class="lead">Venue spotlights, event recaps and planning tips from DJ1203 Productions.</p></div></div>
<section><div class="wrap"><div class="grid g2">""" + "".join(f'<a class="card" href="{f}"><h3>{t}</h3><p class="muted" style="margin:4px 0 8px">{d}</p><p>{x}</p><span class="more">Read more &rarr;</span></a>' for f, t, d, x, _ in POSTS) + "</div></div></section>"
BLOG_ALL = [("blog.html", "Blog | DJ1203 Productions", blog)] + [(f, f"{t} | DJ1203 Productions", post_page(t, d, b)) for f, t, d, x, b in POSTS]
BLOG_DESC = {"blog.html": "Venue spotlights, event recaps and planning tips from DJ1203 Productions, South Bend's hometown DJ."}
BLOG_DESC.update({f: html.unescape(x)[:155] for f, t, d, x, _ in POSTS})

# ---------- CITY PAGES ----------
CITIES = [
 ("mishawaka", "Mishawaka", "about 5 miles", "free",
  "Mishawaka is right next door, so we're there all the time. Wedding receptions, school dances, birthday parties and company get-togethers along the river and across town get the same pro sound and lighting we bring everywhere."),
 ("granger", "Granger", "about 10 miles", "free",
  "Granger is a short drive from our home base, which makes it easy to book us for backyard parties, graduation open houses, wedding receptions and neighborhood events. Setup is quick and travel is free."),
 ("elkhart", "Elkhart", "about 16 miles", "free",
  "Elkhart is well within our free travel zone. We DJ weddings, school dances, quincea&ntilde;eras, company parties and private events across Elkhart, with clean, radio-friendly sets for school and youth events."),
 ("goshen", "Goshen", "about 30 miles", "$150 (26&ndash;50 miles)",
  "We cover Goshen for weddings, school dances, church dances and private parties. Our school and youth sets stay clean and radio-friendly, and our lighting turns gyms and banquet halls into a real dance floor."),
 ("culver", "Culver", "about 40 miles", "$150 (26&ndash;50 miles)",
  "We've played Culver for school events and dances, and we're happy to come back for weddings, formals, graduation parties and lake-season celebrations."),
 ("kalamazoo", "Kalamazoo", "about 70 miles", "$300 (51&ndash;75 miles)",
  "We DJ in Kalamazoo and across Southwest Michigan, including events at Henderson Castle. Weddings, birthdays, college events and parties get full production sound and lighting."),
 ("fort-wayne", "Fort Wayne", "about 90 miles", "$450 (76&ndash;100 miles)",
  "We travel to Fort Wayne for weddings, retail and store events, corporate parties and private celebrations. Tell us your venue and hours, and we'll quote it with travel included."),
]
def city_page(slug, name, miles, travel, intro):
    return f"""<div class="page-hero"><div class="wrap"><p class="eyebrow">{name}, {'MI' if name=='Kalamazoo' else 'IN'}</p><h1>{name} DJ for weddings &amp; events</h1><p class="lead">DJ1203 Productions brings pro sound, lighting and a packed dance floor to {name}. We&rsquo;re based in South Bend, {miles} away.</p>
<div class="cta"><a class="btn" href="book.html">Check my date</a><a class="btn ghost" href="packages.html">See packages</a></div></div></div>
<section><div class="wrap split"><div><h2>DJ service in {name}</h2><p class="muted">{intro}</p>
{ticks([f"Travel to {name}: {travel}. Exact fee is based on your venue address", "Travel fee includes a walkthrough visit before your event", "Every package includes a live DJ/MC, 2 PA speakers, 2 subwoofers and a wireless mic", "Weddings from $1,200, parties and events from $600", "Fully insured, with certificates of insurance for your venue on request", "Hometown Heroes: 10% off for military, first responders, nurses, teachers and truck drivers"])}</div>
<div class="photo"><img src="assets/photos/henderson-djing-wide.jpg" alt="DJ1203 Productions DJ booth and lighting at an event" loading="lazy" style="aspect-ratio:4/3;object-fit:cover"></div></div></section>
<section class="alt"><div class="wrap"><p class="eyebrow">Events we cover in {name}</p><h2>Every kind of event</h2>
<div class="evlist">{"".join(f'<a class="ev" href="{u}"><b>{t}</b><span>{d}</span></a>' for t,d,u,i in cards)}</div></div></section>
<section><div class="wrap" style="max-width:760px"><h2>Also serving nearby</h2><p class="muted">{" &middot; ".join(f'<a href="dj-{s}.html">{n}</a>' for s,n,*_ in CITIES if s!=slug)} &middot; <a href="index.html">South Bend</a></p></div></section>
<section class="band"><div class="wrap"><h2>Booking a {name} event?</h2><p class="lead" style="margin:0 auto 24px">Send your date, venue and hours, and we&rsquo;ll get back to you with availability and a quote.</p><a class="btn" href="book.html">Check my date</a> &nbsp; <a class="btn ghost" href="tel:{TEL}">Call {PHONE}</a></div></section>"""
CITY_ALL = [(f"dj-{s}.html", f"{n} DJ for Weddings & Events | DJ1203 Productions", city_page(s, n, m, t, i)) for s, n, m, t, i in CITIES]
CITY_DESC = {f"dj-{s}.html": f"{n} DJ for weddings, school dances, parties and corporate events. Pro sound and lighting from DJ1203 Productions, based in South Bend. Weddings from $1,200." for s, n, *_ in CITIES}
home = home.replace('across Southwest Michigan. The first 25 miles', 'across Southwest Michigan. <br>DJ pages by area: ' + " &middot; ".join(f'<a href="dj-{s}.html">{n}</a>' for s, n, *_ in CITIES) + '.<br>The first 25 miles')

# ---------- QUOTE CALCULATOR ----------
def qnum(i, label, mx): return f'<label class="qn"><span>{label}</span><select id="{i}">' + "".join(f'<option value="{n}">{n}</option>' for n in range(mx + 1)) + '</select></label>'
quote = f"""<div class="page-hero"><div class="wrap"><p class="eyebrow">Instant estimate</p><h1>Price out your event</h1><p class="lead">Tap your event, pick a package and add what you want. Your price builds as you go, from the same prices on our <a href="packages.html">packages page</a>.</p></div></div>
<section style="padding-top:40px"><div class="wrap qgrid">
<form id="qform" class="qform" autocomplete="off">
<fieldset><legend><i>1</i>What are we celebrating?</legend>
<div id="q-types" class="qtiles qtypes" role="radiogroup" aria-label="Type of event"></div>
<select id="q-type" class="sr" tabindex="-1" aria-hidden="true"></select>
<div class="qf" id="pkg-field" style="margin-top:18px"><span>Pick your package</span><div id="q-pkgs" class="qpkgs"></div></div></fieldset>
<fieldset><legend><i>2</i>Date &amp; time</legend>
<div class="qrow"><label class="qf"><span>Event date</span><input type="date" id="q-date"></label>
<label class="qf"><span>Start time</span><select id="q-start"></select></label>
<label class="qf"><span>End time</span><select id="q-end"></select></label></div>
<p class="qavail" id="q-avail" aria-live="polite"></p>
<p class="qhelp">Package hours are performance time. Setup and teardown happen before and after and don&rsquo;t count against your hours.</p></fieldset>
<fieldset><legend><i>3</i>Venue</legend>
<div class="qrow"><label class="qf"><span>Where is it?</span><select id="q-town"></select></label>
<label class="qf" id="miles-row" hidden><span>Miles from South Bend (46628)</span><input type="number" id="q-miles" min="0" max="500" step="1" inputmode="numeric" placeholder="e.g. 45"></label></div></fieldset>
<fieldset id="q-ld"><legend><i>4</i>Make it yours</legend>
<div id="up-row" class="qtiles"></div>
<div id="disc-field"><p class="qsub" style="margin:18px 0 10px">Pick one discount. Offers can&rsquo;t be combined.</p>
<div class="qtiles qopts">
<label class="qopt"><input type="radio" name="disc" value="none" id="q-d0" checked><span><b>No discount</b></span></label>
<label class="qopt" id="d-promo"><input type="radio" name="disc" value="promo" id="q-d1"><span><b>Free uplighting</b><em>$300 value. Holiday offer for any package booked by Dec 31, 2026</em></span></label>
<label class="qopt" id="d-heroes"><input type="radio" name="disc" value="heroes" id="q-d2"><span><b>Hometown Heroes, 10% off</b><em>Military, first responders, nurses, teachers and truck drivers, on personal events. Just show your ID when you book. We don&rsquo;t copy or keep it.</em></span></label>
</div></div>
</fieldset>
<button type="button" class="qmore" id="q-more-btn" aria-expanded="false" aria-controls="q-more"><span id="q-more-label">Customize more</span><small id="q-more-sub">Extra speakers, lights, totems, tent, ceremony audio and load-in</small></button>
<div id="q-more" hidden>
<p class="qsub" style="margin:0 0 12px">Tap to add. Tap again to remove.</p>
<div id="q-tiles" class="qtiles"></div>
<fieldset style="margin-top:22px"><legend>Stairs &amp; load-in</legend>
<div class="qrow">{qnum("q-stairs", "Flights of stairs with no elevator", 5).replace('<label class="qn">','<label class="qf">')}
<label class="qf"><span>Distance from unloading to setup</span><select id="q-carry"></select></label></div>
<p class="qhelp">Not sure? Leave these at zero. We&rsquo;ll confirm when we visit your venue.</p></fieldset>
</div>
<div id="q-inputs" hidden>
<input type="checkbox" id="q-up"><span id="ceremony-row"></span><input type="checkbox" id="q-cer"><input type="checkbox" id="q-tent">
{qnum("q-pa", "PA", 4)}{qnum("q-sub", "Sub", 4)}{qnum("q-heads", "Heads", 6)}
<select id="q-totems"><option value="none">None</option><option value="single">Single</option><option value="pair">Pair</option></select>
</div>
</form>
<aside class="qside"><div class="card qcard" id="q-out" aria-live="polite"><p class="muted">Loading your estimate&hellip;</p></div>
<p class="qhelp" style="margin-top:14px">Questions? Call or text <a href="tel:{TEL}">{PHONE}</a>.</p></aside>
</div></section>
<div class="qbar" id="q-bar"><div><small>Your estimate</small><b id="q-bar-total">$0</b></div><a class="btn sm" href="#q-out" id="q-bar-go">Review &amp; book</a></div>
<script src="assets/quote.js?v=2"></script>"""
DESC_QUOTE = "Get an instant DJ price estimate for your wedding, school dance, party or college event in South Bend, Fort Wayne and Southwest Michigan, using DJ1203 Productions' posted prices."

D = "DJ1203 Productions: South Bend DJ for weddings, school dances, parties and corporate events. Pro sound, lighting and upfront pricing."
DESC = {"index.html": "South Bend DJ for weddings, school dances, parties and corporate events in Mishawaka, Elkhart, Fort Wayne and Southwest Michigan. Pro sound, lighting and upfront pricing.",
        "packages.html": "DJ packages and pricing in South Bend: weddings from $1,200, parties from $600, school dances, college and corporate events. Travel, overtime and policies explained.",
        "gallery.html": "Photos and video from DJ1203 Productions events: weddings, school dances and parties with pro sound, uplighting and moving head lights in Michiana.",
        "about.html": "Meet Chris and Kelli of DJ1203 Productions, South Bend's hometown DJ and event coordinator team, and learn about our Hometown Heroes discount.",
        "book.html": "Check your date with DJ1203 Productions. Send your event details, get a quote and service agreement, and lock in your DJ with a 50% retainer.",
        "shop.html": "DJ1203 Productions merch: hoodies, hats, tees and beanies.",
        "quote.html": DESC_QUOTE, "faq.html": "Answers about travel fees, venue walkthroughs, song requests, clean music, lighting, setup times, overtime and cancellations from DJ1203 Productions in South Bend."}
ALL = [("index.html", "South Bend DJ for Weddings & Events | DJ1203 Productions", home), ("packages.html", "DJ Packages & Pricing in South Bend | DJ1203 Productions", packages),
                   ("gallery.html", "Gallery | DJ1203 Productions", gallery), ("about.html", "About | DJ1203 Productions", about),
                   ("book.html", "Book Now | DJ1203 Productions", book), ("shop.html", "Shop Merch | DJ1203 Productions", shop),
                   ("faq.html", "DJ FAQ: Travel, Setup, Music & Booking | DJ1203 Productions", faq_page), ("privacy.html", "Privacy Policy | DJ1203 Productions", privacy), ("terms.html", "Terms & Conditions | DJ1203 Productions", terms), ("quote.html", "Instant DJ Price Estimate | DJ1203 Productions", quote)] + CITY_ALL + BLOG_ALL
# ---------- EDM preview (served at /preview/, not indexed) ----------
import os, re, json
import shutil; shutil.rmtree("preview", ignore_errors=True)
import math
LDJSON = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "EntertainmentBusiness", "name": "DJ1203 Productions, LLC", "url": "https://dj1203productions.com", "telephone": "+1-219-608-4119", "email": "chris@dj1203productions.com", "description": "South Bend DJ for weddings, school dances, parties and corporate events with professional sound and lighting.", "areaServed": [{"@type": "City", "name": n} for n in ["South Bend", "Mishawaka", "Elkhart", "Goshen", "Culver", "Fort Wayne", "Kalamazoo"]], "sameAs": [u for _, u in SOCIAL]}) + '</script>'
REEL = """<script>(function(){var v=document.querySelectorAll('.reel video');if(v.length<2)return;var i=0;function next(){var cur=v[i];i=(i+1)%v.length;var n=v[i];n.preload='auto';n.currentTime=0;var p=n.play();if(p&&p.catch)p.catch(function(){});n.classList.add('on');cur.classList.remove('on');setTimeout(function(){cur.pause()},1200)}v.forEach(function(x){x.addEventListener('ended',next)});})();</script>"""
for f, t, body in ALL:
    page = shell(f, t, DESC.get(f, CITY_DESC.get(f, BLOG_DESC.get(f, D))), body)
    page = page.replace('<link rel="icon"', '<link rel="canonical" href="https://dj1203productions.com/' + ('' if f == 'index.html' else f) + '"><link rel="icon"', 1)
    if f == 'faq.html':
        FAQLD = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": html.unescape(q), "acceptedAnswer": {"@type": "Answer", "text": html.unescape(a)}} for q, a in FAQ]}) + '</script>'
        page = page.replace('</head>', FAQLD + '</head>', 1)
    if f == 'index.html':
        page = page.replace('</head>', LDJSON + '</head>', 1)
    page = page.replace('<link rel="stylesheet" href="assets/site.css?v=2">', '<link rel="stylesheet" href="assets/site.css?v=2"><link rel="stylesheet" href="assets/site-edm.css">')
    page = page.replace('family=Oswald:wght@400;500;600', 'family=Oswald:wght@400;500;600;700')
    page = page.replace("</body>", (REEL if f == "index.html" else "") + "</body>")
    page = page.replace('<p class="eyebrow" id="heroes">Hometown Heroes</p>', '<span id="heroes"></span>')
    page = re.sub(r'<p class="eyebrow"><a href="blog.html">Blog</a> &middot; ([^<]+)</p>', r'<p class="meta"><a href="blog.html">Blog</a>, \1</p>', page)
    page = re.sub(r'<p class="eyebrow"[^>]*>.*?</p>', '', page)
    page = re.sub(r'(<h3>|<summary>)(?:&#\d+;)+\s*', r'\1', page)
    page = page.replace(' &rarr;</span>', '</span>').replace(' &rarr;</a>', '</a>')
    open(f, "w").write(page)
print("built")
