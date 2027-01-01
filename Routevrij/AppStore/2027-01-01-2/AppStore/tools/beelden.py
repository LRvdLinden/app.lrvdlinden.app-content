#!/usr/bin/env python3
"""Maakt de App Store-beelden uit de simulatoropnames, in de stijl van Laadvrij.  python3 AppStore/tools/beelden.py <map>
<map> heeft per taal een map (nl, de) met de inhoud van branch 'schermen-<taal>'. Uitvoer: AppStore/screenshots en AppStore/marketing."""
import io, pathlib, sys
from PIL import Image
from playwright.sync_api import sync_playwright
W = pathlib.Path(__file__).resolve().parents[2]; UIT = W / "AppStore"; BRON = pathlib.Path(sys.argv[1]).resolve(); WATCH = "watch" in sys.argv[2:]   # "watch" erachter maakt alleen de Watch-beelden
F = (W / "website/assets/fonts").as_uri()
LOC = {"nl": "nl-NL", "de": "de-DE"}
PAARS, INKT, LIMOEN, PERZIK, LILA, NACHT = ("#5B2CC9", "#fff", "#CDF24E"), ("#1C1533", "#fff", "#CDF24E"), ("#CDF24E", "#1C1533", "#5B2CC9"), ("#FFE6D1", "#1C1533", "#9A3F00"), ("#E2D8FB", "#1C1533", "#5B2CC9"), ("#120C24", "#fff", "#CDF24E")
# opname, naam, kleuren, per taal kop en regel eronder
S = [("navirijstrook-light", "navigatie", PAARS, dict(nl=("Navigeren zonder <em>volger</em>", "Met stem, rijstroken en live verkeer"), de=("Navigieren ohne <em>Verfolger</em>", "Mit Stimme, Fahrstreifen und Live-Verkehr"))),
     ("privacy-light", "privacy", INKT, dict(nl=("Wat achter je ligt, <em>verdwijnt</em>", "Zie precies wat je telefoon verlaat"), de=("Was hinter dir liegt, <em>verschwindet</em>", "Sieh genau, was dein Handy verlässt"))),
     ("navikeuze-light", "routes", LIMOEN, dict(nl=("Kies uit <em>drie routes</em>", "Met reistijd, files en afstand"), de=("Wähle aus <em>drei Routen</em>", "Mit Fahrzeit, Stau und Strecke"))),
     ("navifile-light", "verkeer", PERZIK, dict(nl=("File? Dan <em>rijd je om</em>", "Nederland, Vlaanderen en Duitse snelwegen"), de=("Stau? Dann <em>fahr drum herum</em>", "Autobahnen, Niederlande und Flandern"))),
     ("navi-light", "melding", LILA, dict(nl=("Weet wat er <em>op je weg ligt</em>", "Je hoort het op tijd"), de=("Wisse, was <em>auf dich zukommt</em>", "Du hörst es rechtzeitig"))),
     ("navibestemming-light", "bestemming", PAARS, dict(nl=("Naar huis met <em>één tik</em>", "Ook op de fiets of te voet"), de=("Nach Hause mit <em>einem Tipp</em>", "Auch mit dem Rad oder zu Fuß"))),
     ("naviinst-light", "icoon", PERZIK, dict(nl=("Kies je <em>eigen icoon</em>", "En welke wegen je vermijdt"), de=("Wähle dein <em>eigenes Symbol</em>", "Und welche Straßen du meidest"))),
     ("naviklaar-light", "aankomst", LIMOEN, dict(nl=("Je bent er, <em>vlag uit</em>", "Laat onthouden waar je auto staat"), de=("Du bist da, <em>Flagge hoch</em>", "Merke dir, wo dein Auto steht"))),
     ("navimelden-light", "melden", LILA, dict(nl=("Meld wat <em>je ziet</em>", "Flitsers alleen in Nederland"))),
     ("navi+donker-dark", "donker", NACHT, dict(nl=("Ook fijn <em>in het donker</em>", "Licht, donker of automatisch"), de=("Auch schön <em>im Dunkeln</em>", "Hell, dunkel oder automatisch")))]
# Apple Watch: opname, kleuren, per taal kop en regel. Maat van de Ultra 3 (422 x 514), in alle talen gelijk.
H = [("rit", PAARS, dict(nl=("Afslaan op <em>je pols</em>", "Je Watch tikt op tijd"), de=("Abbiegen am <em>Handgelenk</em>", "Deine Watch tippt dich an"))),
     ("ritstrook", LIMOEN, dict(nl=("De goede <em>rijstrook</em>", "Je ziet hem vooraf"), de=("Der richtige <em>Fahrstreifen</em>", "Rechtzeitig zu sehen"))),
     ("ritwaarschuwing", PERZIK, dict(nl=("File? Je <em>voelt het</em>", "Op tijd gewaarschuwd"), de=("Stau? Du <em>spürst es</em>", "Rechtzeitig gewarnt"))),
     ("ritlijst", LILA, dict(nl=("Alles wat <em>nog komt</em>", "De hele rit op een rij"), de=("Alles, was <em>noch kommt</em>", "Die ganze Fahrt im Blick"))),
     ("riter", INKT, dict(nl=("Je bent er, <em>vlag uit</em>", "Klaar met één tik"), de=("Du bist da, <em>Flagge hoch</em>", "Fertig mit einem Tipp")))]
KOP = dict(nl=("Navigeren zonder <em>volger</em>", "Gratis, zonder reclame en zonder account", "Met stem, rijstroken en live verkeer"), de=("Navigieren ohne <em>Verfolger</em>", "Kostenlos, ohne Werbung und ohne Konto", "Mit Stimme, Fahrstreifen und Live-Verkehr"))
PIJL = "M256 78L386 316Q394 336 372 330L256 291L140 330Q118 336 126 316Z"
LOGO = f'<svg viewBox="0 0 512 512"><rect width="512" height="512" rx="116" fill="#5B2CC9"/><path d="{PIJL}" fill="#fff" stroke="#fff" stroke-width="22" stroke-linejoin="round"/><g fill="#CDF24E"><circle cx="256" cy="356" r="27"/><circle cx="256" cy="414" r="19" opacity=".75"/><circle cx="256" cy="458" r="12" opacity=".5"/></g></svg>'
CSS = f'''@font-face{{font-family:B;src:url({F}/bricolage.woff2);font-weight:200 800}}@font-face{{font-family:G;src:url({F}/figtree.woff2);font-weight:300 900}}
*{{box-sizing:border-box}}body{{margin:0;overflow:hidden;position:relative;font-family:G}}h1{{font:700 1em/1.02 B;letter-spacing:-.035em;margin:0;text-wrap:balance}}h1 em{{font-style:normal}}p{{margin:.35em 0 0;font-weight:500;opacity:.86}}
.t{{background:#0B0716;position:absolute;box-shadow:0 .04em .12em rgba(0,0,0,.18),0 3vw 7vw rgba(28,21,51,.34)}}.t img{{display:block;width:100%}}.t .k{{overflow:hidden;position:relative}}.eil{{position:absolute;left:50%;transform:translateX(-50%);background:#000;border-radius:99vw}}'''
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
    b = p.chromium.launch(channel="chrome", args=["--no-sandbox", "--allow-file-access-from-files"]); gewoon = b.new_page(); fijne = b.new_page(device_scale_factor=4); mist = []
    if WATCH: S = []
    def maak(html, w, h, doel, fijn=1):
        t = UIT / "_t.html"; t.write_text(f'<!doctype html><meta charset="utf-8"><style>{CSS}body{{width:{w}px;height:{h}px}}</style>{html}', encoding="utf-8")
        g = fijne if fijn > 1 else gewoon; g.set_viewport_size({"width": w, "height": h}); g.goto(t.as_uri()); g.evaluate("document.fonts.ready"); g.wait_for_timeout(250)
        if (r := g.evaluate("(()=>{const h=document.querySelector('h1'),t=document.querySelector('.t').getBoundingClientRect(),p=document.querySelector('p').getBoundingClientRect();return [h.scrollWidth>h.clientWidth+1, h.getBoundingClientRect().height/parseFloat(getComputedStyle(h).fontSize), p.bottom>t.top&&p.right>t.left]})()"))[0] or r[1] > 3.2 or r[2]: mist.append(("tekst past niet", doel.name, doel.parts[-3:], r))
        doel.parent.mkdir(parents=True, exist_ok=True); i = Image.open(io.BytesIO(g.screenshot())).convert("RGB"); i = i.resize((w, h), Image.LANCZOS) if fijn > 1 else i; assert i.size == (w, h), i.size; i.save(doel, optimize=True); t.unlink()
    for taal, loc in LOC.items():
        if not (BRON / taal).exists(): print('geen opnames voor', taal); continue
        for map_, w, h in (("iphone-6.3", 1206, 2622), ("iphone-6.1", 1179, 2556), ("ipad-13", 2064, 2752)):
            ip = map_ == "ipad-13"; n = 0
            for s, naam, (vl, tk, ac), zin in S:
                if taal not in zin: continue
                n += 1; kop, sub = zin[taal]; f = BRON / taal / map_ / f"{s}.png"
                if not f.exists(): mist.append(("ontbreekt", str(f))); continue
                maat = w * (.072 if ip else .1)
                maak(f'<style>body{{background:{vl};color:{tk}}}em{{color:{ac}}}</style><div style="position:absolute;left:{w*.055}px;right:{w*.055}px;top:{h*.05}px;text-align:center"><h1 style="font-size:{maat}px">{kop}</h1><p style="font-size:{maat*.43}px">{sub}</p></div>'
                     + toestel(f, w * (.70 if ip else .77), ip)(f"left:50%;transform:translateX(-50%);top:{h*(.225 if ip else .222)}px"), w, h, UIT / "screenshots" / loc / map_ / f"{n:02d}_{naam}_{w}x{h}.png")
        for n, (o, (vl, tk, ac), zin) in enumerate(H, 1):
            f = BRON / taal / "watch-ultra" / f"{o}-light.png"; kop, sub = zin[taal]
            if not f.exists(): mist.append(("ontbreekt", str(f))); continue
            maak(f'<style>body{{background:{vl};color:{tk}}}em{{color:{ac}}}h1 em{{display:block}}</style><div style="position:absolute;z-index:2;left:12px;right:12px;top:20px;text-align:center"><h1 style="font-size:37px">{kop}</h1><p style="font-size:17px;margin-top:5px;font-weight:600">{sub}</p></div>' + horloge(f), 422, 514, UIT / "screenshots" / loc / "watch-ultra-3" / f"{n:02d}_{o}_422x514.png", 4)
        if WATCH: continue
        I = BRON / taal / "iphone-6.3"; kop, r1, r2 = KOP[taal]
        for naam, w, h in (("header", 5244, 2950), ("header", 3840, 1646), ("search", 5244, 2950), ("search", 3840, 2560), ("search", 1920, 1280)):
            bw = min(w * .19, h * .36); q, c = toestel(I / "navirijstrook-light.png", bw), toestel(I / "privacy-light.png", bw); fs = min(w * .062, h * .115)
            maak(f'<style>body{{background:#5B2CC9;color:#fff}}em{{color:#CDF24E}}.lg svg{{display:block;width:{fs*1.15}px;border-radius:{fs*.26}px;outline:{fs*.03}px solid rgba(255,255,255,.35)}}</style><div style="position:absolute;left:{w*.075}px;top:50%;transform:translateY(-50%);width:{w*.44}px"><div class="lg" style="display:flex;align-items:center;gap:{fs*.3}px;font:700 {fs*.62}px B">{LOGO}Routevrij</div><h1 style="font-size:{fs}px;margin-top:{fs*.55}px">{kop}</h1><p style="font-size:{fs*.36}px;margin-top:{fs*.4}px">{r1 if naam == "header" else r2}</p></div>'
                 + c(f"right:{w*.075}px;top:{h*.2}px;transform:rotate(5deg)") + q(f"right:{w*.075+bw*1.02}px;top:{h*.1}px;transform:rotate(-4deg)"), w, h, UIT / "marketing" / loc / f"{naam}_{w}x{h}.png")
    b.close(); print(*mist, sep="\n"); print("klaar,", len(mist), "punten")
