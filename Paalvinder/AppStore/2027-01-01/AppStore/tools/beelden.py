#!/usr/bin/env python3
# © 2027 PixelForges. Alle rechten voorbehouden.
# Deze code (geheel of gedeeltelijk) is eigendom van PixelForges en mag niet
# worden gekopieerd, hergebruikt, aangepast of verspreid zonder voorafgaande
# schriftelijke toestemming.
# Toestemming aanvragen: https://pixelforges.nl (contactformulier) of hallo@pixelforges.nl
#
# © 2027 PixelForges. All rights reserved.
# This code (in whole or in part) is the property of PixelForges and may not be
# copied, reused, modified or distributed without prior written permission.
# Request permission: https://pixelforges.nl (contact form) or hallo@pixelforges.nl
"""Maakt de App Store-beelden van Paalvinder uit de simulatoropnames, met dezelfde opbouw als Routevrij.  python3 AppStore/tools/beelden.py <map>
<map> is de inhoud van branch 'schermen-nl'. Uitvoer: AppStore/screenshots en AppStore/marketing."""
import io, pathlib, sys
from PIL import Image
from playwright.sync_api import sync_playwright
W = pathlib.Path(__file__).resolve().parents[2]; UIT = W / "AppStore"; BRON = pathlib.Path(sys.argv[1]).resolve(); LOC = "nl-NL"
F = (W / "web/assets/fonts").as_uri()
GROEN, INKT, GEEL, MINT, ROOD = ("#00703C", "#fff", "#FFC917"), ("#14211C", "#fff", "#FFC917"), ("#FFC917", "#1F2625", "#A30D24"), ("#D5E8DE", "#1F2625", "#00703C"), ("#C8102E", "#fff", "#FFC917")
# opname, naam, kleuren, kop, regel eronder
S = [("nu-light", "nu", GROEN, "Weet altijd <em>waar je staat</em>", "Ook zonder bereik"),
     ("hulp-light", "hulp", ROOD, "Pech? <em>Lees dit voor</em>", "En bel met één tik"),
     ("meldingen-light", "meldingen", GEEL, "File of ongeval? <em>Je ziet het</em>", "Op jouw wegen of in heel Nederland"),
     ("regels-light", "mijn-wegen", MINT, "Een seintje voor <em>jouw weg</em>", "Op de dagen en tijden dat jij rijdt"),
     ("kaart-light", "kaart", GROEN, "Zoek <em>elke paal</em>", "Op weg, getal of plaats"),
     ("paal-light", "paal", MINT, "Alles over <em>één paal</em>", "Snelheid, drukte en borden erboven"),
     ("nu+donker-dark", "donker", INKT, "Ook fijn <em>in het donker</em>", "Licht, donker of automatisch")]
H = [("nu", GROEN, "Je paal op <em>je pols</em>", "Je iPhone blijft in je zak"), ("straks", GEEL, "Wat er <em>verderop is</em>", "Met de afstand erbij"), ("hulp", ROOD, "Pech? <em>Lees voor</em>", "Weg, rijbaan en paal")]
LOGO = (W / "web/assets/icoon.svg").read_text()
CSS = "".join(f"@font-face{{font-family:O;src:url({F}/overpass-{w}.woff2);font-weight:{w}}}" for w in (600, 900)) + '''
*{box-sizing:border-box}body{margin:0;overflow:hidden;position:relative;font-family:O}h1{font:900 1em/1.04 O;letter-spacing:-.015em;margin:0;text-wrap:balance}h1 em{font-style:normal}p{margin:.35em 0 0;font-weight:600}
.t{background:#10181A;position:absolute;box-shadow:0 .04em .12em rgba(0,0,0,.18),0 3vw 7vw rgba(0,30,16,.32)}.t img{display:block;width:100%}.t .k{overflow:hidden;position:relative}.eil{position:absolute;left:50%;transform:translateX(-50%);background:#000;border-radius:99vw}'''
def toestel(bron, breed, ipad=False):
    """Telefoon of tablet om een echte opname; breed = breedte van het scherm in pixels."""
    r = breed * (.036 if ipad else .135); rand = breed * (.03 if ipad else .027)
    eil = "" if ipad else f'<i class="eil" style="top:{breed*.028:.1f}px;width:{breed*.31:.1f}px;height:{breed*.092:.1f}px"></i>'
    return lambda css: f'<div class="t" style="width:{breed+2*rand:.1f}px;padding:{rand:.1f}px;border-radius:{r+rand:.1f}px;{css}"><div class="k" style="border-radius:{r:.1f}px"><img src="{pathlib.Path(bron).as_uri()}">{eil}</div></div>'
def horloge(bron):
    """Stoere Watch in titanium om een echte opname (getekend, scherm 248 breed)."""
    b, h, rx = 248, 302, 50
    return f'''<div class="t w" style="left:50%;top:138px;width:{b+42}px;height:{h+42}px;margin-left:{-(b+42)/2}px;background:none;box-shadow:none"><style>.w i,.w .k{{position:absolute}}.band{{left:50%;width:196px;margin-left:-98px;background:linear-gradient(90deg,#17131f,#34303f 18%,#2b2735 82%,#17131f)}}</style>
<i class="band" style="top:-9px;height:60px;border-radius:12px 12px 0 0"></i><i class="band" style="bottom:-120px;height:170px"></i>
<i style="left:-7px;top:118px;width:16px;height:76px;border-radius:6px;background:linear-gradient(90deg,#C9530F,#FF8A3C)"></i>
<i style="right:-9px;top:66px;width:26px;height:150px;border-radius:15px;background:linear-gradient(90deg,#A39E97,#CFCAC3 60%,#8E8982)"></i><i style="right:-15px;top:82px;width:14px;height:54px;border-radius:5px;background:repeating-linear-gradient(#77726B 0 2px,#C4BFB8 2px 4px)"></i><i style="right:-15px;top:105px;width:14px;height:5px;background:#F0772B"></i><i style="right:-11px;top:154px;width:8px;height:46px;border-radius:4px;background:#8E8982"></i>
<i style="inset:0;border-radius:{rx+20}px;background:linear-gradient(135deg,#E6E1DA,#B9B3AB 45%,#D6D1CA 70%,#9C968E);box-shadow:0 14px 30px rgba(28,21,51,.34)"></i><i style="inset:7px;border-radius:{rx+13}px;background:linear-gradient(315deg,#DAD5CE,#A8A29A)"></i><i style="inset:10px;border-radius:{rx+10}px;background:#000"></i>
<div class="k" style="left:21px;top:21px;width:{b}px;height:{h}px;border-radius:{rx}px;overflow:hidden;background:#000"><img src="{pathlib.Path(bron).as_uri()}" style="width:100%;height:100%;object-fit:cover"></div></div>'''
with sync_playwright() as p:
    b = p.chromium.launch(args=["--allow-file-access-from-files"]); gewoon = b.new_page(); fijne = b.new_page(device_scale_factor=4); mist = []
    def maak(html, w, h, doel, fijn=1):
        t = UIT / "_t.html"; t.write_text(f'<!doctype html><meta charset="utf-8"><style>{CSS}body{{width:{w}px;height:{h}px}}</style>{html}', encoding="utf-8")
        g = fijne if fijn > 1 else gewoon; g.set_viewport_size({"width": w, "height": h}); g.goto(t.as_uri()); g.evaluate("document.fonts.ready"); g.wait_for_timeout(250)
        if (r := g.evaluate("(()=>{const h=document.querySelector('h1'),t=document.querySelector('.t').getBoundingClientRect(),p=document.querySelector('p').getBoundingClientRect();return [h.scrollWidth>h.clientWidth+1, h.getBoundingClientRect().height/parseFloat(getComputedStyle(h).fontSize), p.bottom>t.top&&p.right>t.left]})()"))[0] or r[1] > 3.2 or r[2]: mist.append(("tekst past niet", doel.name, r))
        doel.parent.mkdir(parents=True, exist_ok=True); i = Image.open(io.BytesIO(g.screenshot())).convert("RGB"); i = i.resize((w, h), Image.LANCZOS) if fijn > 1 else i; assert i.size == (w, h), i.size; i.save(doel, optimize=True); t.unlink()
    for map_, w, h in (("iphone-6.3", 1206, 2622), ("iphone-6.1", 1179, 2556), ("ipad-13", 2064, 2752)):
        ip = map_ == "ipad-13"
        for n, (s, naam, (vl, tk, ac), kop, sub) in enumerate(S, 1):
            f = BRON / map_ / f"{s}.png"
            if not f.exists(): mist.append(("ontbreekt", str(f))); continue
            maat = w * (.072 if ip else .1)
            maak(f'<style>body{{background:{vl};color:{tk}}}em{{color:{ac};display:block}}</style><div style="position:absolute;left:{w*.055}px;right:{w*.055}px;top:{h*.05}px;text-align:center"><h1 style="font-size:{maat}px">{kop}</h1><p style="font-size:{maat*.43}px">{sub}</p></div>'
                 + toestel(f, w * (.70 if ip else .77), ip)(f"left:50%;transform:translateX(-50%);top:{h*(.225 if ip else .222)}px"), w, h, UIT / "screenshots" / LOC / map_ / f"{n:02d}_{naam}_{w}x{h}.png")
    for n, (o, (vl, tk, ac), kop, sub) in enumerate(H, 1):
        f = BRON / "watch-ultra" / f"{o}-light.png"
        if not f.exists(): mist.append(("ontbreekt", str(f))); continue
        maak(f'<style>body{{background:{vl};color:{tk}}}em{{color:{ac}}}h1 em{{display:block}}</style><div style="position:absolute;z-index:2;left:12px;right:12px;top:20px;text-align:center"><h1 style="font-size:37px">{kop}</h1><p style="font-size:17px;margin-top:5px">{sub}</p></div>' + horloge(f), 422, 514, UIT / "screenshots" / LOC / "watch-ultra-3" / f"{n:02d}_{o}_422x514.png", 4)
    I = BRON / "iphone-6.3"
    if (I / "nu-light.png").exists():
        for naam, w, h in (("header", 5244, 2950), ("header", 3840, 1646), ("search", 5244, 2950), ("search", 3840, 2560), ("search", 1920, 1280)):
            bw = min(w * .19, h * .36); q, c = toestel(I / "nu-light.png", bw), toestel(I / "hulp-light.png", bw); fs = min(w * .062, h * .115)
            maak(f'<style>body{{background:#00703C;color:#fff}}em{{color:#FFC917;display:block}}.lg svg{{display:block;width:{fs*1.15}px}}</style><div style="position:absolute;left:{w*.075}px;top:50%;transform:translateY(-50%);width:{w*.46}px"><div class="lg" style="display:flex;align-items:center;gap:{fs*.3}px;font:900 {fs*.62}px O">{LOGO}Paalvinder</div><h1 style="font-size:{fs}px;margin-top:{fs*.55}px">Weet altijd <em>waar je staat</em></h1><p style="font-size:{fs*.36}px;margin-top:{fs*.4}px">{"Gratis, zonder reclame en zonder account" if naam == "header" else "Ook zonder bereik, met alle 160.000 palen"}</p></div>'
                 + c(f"right:{w*.075}px;top:{h*.2}px;transform:rotate(5deg)") + q(f"right:{w*.075+bw*1.02}px;top:{h*.1}px;transform:rotate(-4deg)"), w, h, UIT / "marketing" / LOC / f"{naam}_{w}x{h}.png")
    b.close(); print(*mist, sep="\n"); print("klaar,", len(mist), "punten")
