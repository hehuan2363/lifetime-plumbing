"""Builds the site. Run: python3 build.py
When the real domain is ready, change BASE and run it again."""
import json, html, pathlib
from datetime import date
BASE = "https://hehuan2363.github.io/lifetime-plumbing/"
NAME, TEL, SHOW = "Lifetime Plumbing and Heating", "+14168181962", "416-818-1962"
MAPS = "https://maps.app.goo.gl/YXmD6u3uJSffBKck6"
ROOT = pathlib.Path(__file__).parent
ID = BASE + "#business"
BUSINESS = {"@type": ["Plumber", "HVACBusiness"], "@id": ID, "name": NAME, "url": BASE, "telephone": TEL,
  "image": BASE + "images/share.jpg", "logo": BASE + "images/logo.png",
  "address": {"@type": "PostalAddress", "streetAddress": "9109 Ninth Line", "addressLocality": "Georgetown", "addressRegion": "ON", "postalCode": "L0P 1K0", "addressCountry": "CA"},
  "geo": {"@type": "GeoCoordinates", "latitude": 43.6107953, "longitude": -79.8488067}, "hasMap": MAPS,
  "openingHoursSpecification": {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"], "opens": "00:00", "closes": "23:59"},
  "paymentAccepted": "Credit card", "areaServed": [{"@type": "City", "name": n + ", Ontario"} for n in ["Halton Hills","Georgetown","Acton","Milton"]],
  "sameAs": ["https://www.facebook.com/MaryamMechanical/", "https://ca.nextdoor.com/pages/lifetime-plumbing-and-heating-halton-hills-on/"]}

PAGES = [
 dict(slug="emergency-plumber", nav="Emergency plumber", title="Emergency Plumber in Halton Hills & Georgetown, 24 Hours",
  desc="Burst pipe, backed-up drain or no hot water in Georgetown, Acton or Milton? Call 416-818-1962, open 24 hours. See what to do while you wait.",
  h1="Emergency plumber in Halton Hills, open 24 hours", intro="Burst pipe, backed-up drain, no heat or no hot water: call, tell us what you see, and we will talk you through the first steps.",
  img="kitchen-faucet", alt="Water running from a brass kitchen faucet into a steel sink",
  warn="<h2>Smell gas?</h2><p>Leave the house right away. Don't touch switches or use a phone inside. From outside, call 911 or the Enbridge Gas emergency line at <a href='tel:+18667635427'>1-866-763-5427</a>. Call a plumber after they say it is safe.</p>",
  a=("Water is coming in", "ol", ["Close the main shut-off valve. It is usually where the water line enters the house, often in the basement near the meter.","Open a tap on the lowest floor to drain the pipes.","If water is near outlets or the electrical panel, stay out of that area.","Take photos for your insurer, then call us."]),
  b=("The drain is backing up", "ol", ["Stop using water everywhere: taps, toilets, dishwasher and laundry.","Keep people and pets away from the water. It may be sewage.","Notice which drain backed up first. It helps us find the blockage.","Call us before pouring in drain cleaner, which can burn whoever opens the pipe."]),
  quote=("Whether it's an unexpected emergency or a smaller job that needs attention, he always finds a way to fit me into his schedule and get things taken care of.","Andrew A"),
  faq=[("What should I do about a frozen pipe?","Open the tap it feeds, then warm the pipe slowly with a hair dryer, starting from the tap end. Never use an open flame. If the pipe has split, or you can't reach it, close the main valve and call."),
       ("Where is my main shut-off valve?","In most houses it is in the basement, on the wall facing the street, beside the water meter. On a well, look near the pressure tank. Find it before you need it and check that it turns."),
       ("Are you really open 24 hours?","Yes, seven days a week. Call 416-818-1962.")]),
 dict(slug="drain-cleaning-backwater-valves", nav="Drains and backwater valves", title="Drain Cleaning & Backwater Valves in Halton Hills",
  desc="Drain cleaning, drain replacement and backwater valve installation in Georgetown, Acton and Milton. Ask about Halton Region's flooding subsidy.",
  h1="Drain cleaning and backwater valves in Halton Hills", intro="We clear blocked drains, replace old cast iron and copper drain pipe, and install backwater valves that help keep sewage out of your basement.",
  img="drain-pump", alt="Pump and pipe lifted out of the ground beside a drain machine in a Halton yard",
  a=("Signs the main drain needs attention","ul",["More than one fixture is slow at the same time","The basement floor drain bubbles or backs up","Toilets gurgle when a tub or washer drains","You smell sewage in the basement","The same drain blocks again soon after clearing"]),
  b=("What we do","ul",["Drain cleaning for homes and commercial properties","Cast iron and copper drain replacement","New ABS stacks, vents and branch drains","Backwater valves for the basement, laundry or individual units","Access sleeves, so the valve can be checked later"]),
  quote=("What stood out most was his honesty. […] He always told us upfront what he thought the best approach was, even when that meant less work for him.","Huan He"),
  faq=[("What does a backwater valve do?","It lets waste water flow out of your house and closes if the city sewer starts pushing back. While it is closed, don't run water inside, because it has nowhere to go."),
       ("Is there a subsidy for a backwater valve in Halton?","Halton Region runs a basement flooding prevention subsidy that can cover part of the cost for homes on the municipal sewer. Valves installed outside the house don't qualify. Amounts and rules change, so <a href='https://www.halton.ca/repository/basement-flooding-prevention-subsidy-application'>read the Region's application</a> before you book the work."),
       ("Does every house need one?","No. It depends on your drains and whether you have a basement on a municipal sewer. We look first, then tell you if it makes sense.")]),
 dict(slug="water-heaters-furnaces", nav="Water heaters and furnaces", title="Water Heater & Furnace Repair in Halton Hills | Tankless",
  desc="Tank and tankless water heaters, boilers and furnaces repaired or replaced in Georgetown, Acton and Milton. Get repair and replacement prices side by side.",
  h1="Water heaters, boilers and furnaces in Halton Hills", intro="No hot water or no heat? We find the cause, then give you the price to fix it and the price to replace it.",
  img="tankless-water-heater", alt="White wall-hung tankless unit with vent pipes in a Halton basement",
  a=("When to call","ul",["Water around the base of the tank","Hot water runs out sooner than it used to","Rusty or cloudy hot water","A furnace that starts, then shuts off","An error code on a tankless unit or boiler"]),
  b=("What we do","ul",["Tank water heater repair and replacement","Tankless water heater installation","Boilers and combi boilers","Furnace diagnosis, repair and replacement","Venting and gas connections for new equipment","Water softeners"]),
  quote=("He will give you an honest opinion and complete the necessary work at a reasonable price. I recommend this business to all my friends and family.","Katie Bonnici"),
  faq=[("Tank or tankless: which is better?","A tank costs less to buy and is simpler to swap. A tankless unit saves floor space and doesn't run out, but it may need a larger gas line and new venting. We price both for your house."),
       ("Should I repair or replace my furnace?","It depends on the part, the age of the furnace and the labour. A major part can cost nearly as much as a new unit, so we show you both prices before you decide."),
       ("Can one unit heat the house and the water?","Yes. A combi boiler does both. A regular water heater is not sized to heat a whole home.")]),
 dict(slug="gas-lines-fireplaces", nav="Gas lines and fireplaces", title="Gas Line Installation & Gas Fireplaces in Halton Hills",
  desc="Gas lines for stoves, fireplaces, dryers, furnaces and water heaters in Georgetown, Acton and Milton. Undersized gas lines upgraded.",
  h1="Gas lines and gas fireplaces in Halton Hills", intro="We run and upsize gas lines from the meter to the appliance, and install gas fireplaces and stoves.",
  img="gas-fireplace", alt="Gas fireplace installed in a white mantel with columns",
  a=("Signs the gas line is too small","ul",["The furnace struggles when the water heater is running","A new tankless unit shuts off or shows an ignition error","You are adding a stove, fireplace, dryer or second water heater"]),
  b=("What we do","ul",["New gas lines from the meter","Larger gas lines for added appliances","Gas fireplace and stove hookups","Furnace, boiler and water heater connections","Gas dryer connections"]),
  quote=("He has put in two new gas fireplaces for us, a new gas line for a kitchen stove, and upgraded the gas line for our home. […] I would trust Daniel to do any work, repairs, or new installation of services.","Emily Leandertz"),
  faq=[("Do I need a bigger gas line for a tankless water heater?","Often, yes. A tankless unit burns more gas at once than a tank. We add up what every appliance in the house needs before we size the pipe."),
       ("Can I switch from an electric stove to gas?","Usually, if a gas line can reach the kitchen and the meter can supply it. We check both before we quote."),
       ("What do I do if I smell gas?","Leave, then call 911 or Enbridge Gas at 1-866-763-5427 from outside. Don't use switches or phones in the house.")]),
 dict(slug="renovation-plumbing", nav="Renovation plumbing", title="Bathroom, Basement & Renovation Plumbing in Halton Hills",
  desc="Plumbing rough-ins and finishing for bathrooms, basements, kitchens and multi-unit buildings in Georgetown, Acton and Milton.",
  h1="Bathroom, basement and renovation plumbing in Halton Hills", intro="From moving one sink to replumbing an apartment building. We rough in the pipes before drywall, then come back to fit the fixtures.",
  img="laundry-rough-in", alt="Drain pipe, water lines and a laundry box fitted between wall studs before drywall",
  a=("Before the walls close","ul",["ABS drains, stacks and vents","PEX and copper water lines","Tub and shower valves","Toilet, sink and kitchen rough-ins","Laundry boxes and drains"]),
  b=("After the finishes go in","ul",["Toilets, sinks and faucets","Tubs and shower trim","Dishwasher hookups","Leak checks on what we connected"]),
  quote=("I hired Giovanni for a large plumbing scope on our multi-unit renovation and I’m very satisfied with his work. He’s professional, and his work is clean and neat.","Huan He"),
  faq=[("When should I call a plumber for a renovation?","Before you frame or order fixtures. Drain positions decide where a toilet or shower can go, and changing them later costs more."),
       ("Can I do part of the work myself?","Ask us. Quotes list labour and materials by item, so you can see which parts you might take on."),
       ("Can you add a basement bathroom?","Usually. We check the depth and position of the main drain first, because that decides whether the new drains can run by gravity or need a pump.")]),
]
e = html.escape
def head(title, desc, url, up, graph, img="images/share.jpg"):
    return f'''<!DOCTYPE html>
<html lang="en-CA"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#1746a2">
<meta property="og:type" content="website"><meta property="og:locale" content="en_CA"><meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}favicon.ico"><link rel="apple-touch-icon" href="{up}images/logo.png">
<link rel="preload" href="{up}fonts/barlow-condensed-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}style.css">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":graph}, ensure_ascii=False)}</script>
</head><body>
<div class="top"><div class="in">
<header><a class="name" href="{up or './'}"><img src="{up}images/logo.webp" alt="" width="84" height="84">{NAME}</a><nav aria-label="Main"><a href="{up}#services">Services</a><a href="{up}#work">Recent work</a><a href="{up}#reviews">Reviews</a><a href="#contact">Contact</a></nav></header>
'''
def foot(up):
    links = "".join(f'<a href="{up}{p["slug"]}/">{p["nav"]}</a>' for p in PAGES)
    return f'''
<section class="call" id="contact"><div class="in"><h2>Tell us what's going on</h2><a class="tel" href="tel:{TEL}">{SHOW}</a><p>Open 24 hours, seven days a week. Credit cards accepted.</p>
<footer><p>{NAME}<br>9109 Ninth Line, Georgetown, ON L0P 1K0<br>Serving Halton Hills, Georgetown, Acton, Milton and the GTA</p><nav aria-label="Services" style="margin-top:14px">{links}</nav></footer></div></section>
<div class="bar"><a href="tel:{TEL}">Call {SHOW}</a></div>
'''
def lst(t):
    h, tag, items = t
    return f'<section><h2>{h}</h2><{tag}>' + "".join(f"<li>{i}</li>" for i in items) + f"</{tag}></section>"

(ROOT/"index.html").write_text(head("HVAC & Plumber in Halton Hills, Georgetown | Lifetime Plumbing",
  "HVAC, plumbing, drains, gas lines and heating in Georgetown, Acton and Milton. Open 24 hours, 5.0 stars from 72 Google reviews. Call 416-818-1962.", BASE, "",
  [BUSINESS, {"@type":"WebSite","name":NAME,"url":BASE,"publisher":{"@id":ID}}]) + (ROOT/"src/home.html").read_text() + foot("") + '<script src="house.js" defer></script></body></html>\n')
for p in PAGES:
    url = BASE + p["slug"] + "/"
    g = [BUSINESS, {"@type":"Service","name":p["nav"],"description":p["desc"],"url":url,"provider":{"@id":ID},"areaServed":BUSINESS["areaServed"]},
         {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE},{"@type":"ListItem","position":2,"name":p["nav"],"item":url}]}]
    warn = f'<div class="warn">{p["warn"]}</div>' if p.get("warn") else ""
    faq = "".join(f"<details{' open' if i==0 else ''}><summary>{q}</summary><p>{a}</p></details>" for i,(q,a) in enumerate(p["faq"]))
    more = "".join(f'<li><a href="../{o["slug"]}/">{o["nav"]}</a></li>' for o in PAGES if o is not p)
    d = ROOT/p["slug"]; d.mkdir(exist_ok=True)
    (d/"index.html").write_text(head(p["title"], p["desc"], url, "../", g) + f'''<div class="crumb"><a href="../">Home</a> / {p["nav"]}</div>
<div class="sub"><div><h1>{p["h1"]}</h1><p>{p["intro"]}</p><a class="btn" href="tel:{TEL}">Call {SHOW}</a></div>
<img src="../images/{p["img"]}.webp" alt="{e(p["alt"])}" width="960" height="720" fetchpriority="high"></div></div></div>
<main><div class="in body">{warn}{lst(p["a"])}{lst(p["b"])}</div>
<div class="said"><div class="in"><blockquote>“{p["quote"][0]}”<cite>{p["quote"][1]}, <a href="{MAPS}">Google review</a></cite></blockquote></div></div>
<section class="in faq"><h2>Common questions</h2>{faq}</section>
<section class="in more"><h2>Other work we do</h2><ul>{more}</ul></section></main>''' + foot("../") + "</body></html>\n")
urls = [BASE] + [BASE + p["slug"] + "/" for p in PAGES]
(ROOT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc><lastmod>{date.today()}</lastmod></url>\n" for u in urls) + "</urlset>\n")
(ROOT/"robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
(ROOT/"404.html").write_text(head("Page not found | " + NAME, "This page does not exist.", BASE, BASE, [BUSINESS]).replace("index,follow,max-image-preview:large","noindex") + f'<div class="sub"><div><h1>That page isn\'t here</h1><p>Go to the <a href="{BASE}">home page</a>, or call us.</p><a class="btn" href="tel:{TEL}">Call {SHOW}</a></div></div></div></div>' + foot(BASE) + "</body></html>\n")
print("built", len(urls), "pages")
