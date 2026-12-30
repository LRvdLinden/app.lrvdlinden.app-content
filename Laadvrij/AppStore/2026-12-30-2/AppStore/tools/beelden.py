#!/usr/bin/env python3
"""Maakt de App Store-beelden uit de simulatoropnames.  python3 AppStore/tools/beelden.py <map met branch 'schermen'>
De opnames komen uit de werkstroom Schermen (.github/workflows/schermen.yml). Uitvoer: AppStore/screenshots en AppStore/marketing."""
import io, pathlib, sys
from PIL import Image
from playwright.sync_api import sync_playwright
W = pathlib.Path(__file__).resolve().parents[2]; UIT = W / "AppStore"; BRON = pathlib.Path(sys.argv[1]).resolve()
F = (W / "website/assets/fonts").as_uri(); ICOON = (W / "website/assets/icon-512.png").as_uri()
# opname, kop, regel eronder, achtergrond, tekstkleur, accent
S = [("vrij-light", "Weet wanneer je paal <em>vrij is</em>", "Je vaste laadpaal in één oogopslag", "#5B2CC9", "#fff", "#CDF24E"),
     ("blad-light", "Bezet? Krijg <em>een seintje</em>", "We kijken elke minuut voor je", "#FFE6D1", "#1C1533", "#9A3F00"),
     ("reisplan-light", "Plan je reis met <em>laadstops</em>", "Berekend voor jouw auto", "#1C1533", "#fff", "#CDF24E"),
     ("prijzen-light", "Laad waar het <em>goedkoop</em> is", "Prijzen per kWh op de kaart", "#CDF24E", "#1C1533", "#5B2CC9"),
     ("drukte-light", "Zie wanneer het <em>rustig</em> is", "Verwachte drukte per uur", "#E2D8FB", "#1C1533", "#5B2CC9"),
     ("passen-light", "Reken met je <em>eigen laadpas</em>", "Laadvrij zoekt de voordeligste", "#FFE6D1", "#1C1533", "#9A3F00"),
     ("kaart-light", "Alle palen op <em>één kaart</em>", "Openbare laadpalen in Nederland", "#5B2CC9", "#fff", "#CDF24E"),
     ("auto-light", "Kies je <em>eigen auto</em>", "Ruim 700 modellen, of vul hem zelf in", "#CDF24E", "#1C1533", "#5B2CC9"),
     ("meldingen-light", "Jij kiest<br><em>zelf wanneer</em>", "Buiten je tijden blijft het stil", "#E2D8FB", "#1C1533", "#5B2CC9"),
     ("bezet-dark", "Ook fijn <em>in het donker</em>", "Licht, donker of automatisch", "#120C24", "#fff", "#CDF24E")]
CSS = f'''@font-face{{font-family:B;src:url({F}/bricolage.woff2);font-weight:200 800}}@font-face{{font-family:G;src:url({F}/figtree.woff2);font-weight:300 900}}
*{{box-sizing:border-box}}body{{margin:0;overflow:hidden;position:relative;font-family:G}}h1{{font:700 1em/1.02 B;letter-spacing:-.035em;margin:0;text-wrap:balance}}h1 em{{font-style:normal}}p{{margin:.35em 0 0;font-weight:500;opacity:.86}}
.t{{background:#0B0716;position:absolute;box-shadow:0 .04em .12em rgba(0,0,0,.18),0 3vw 7vw rgba(28,21,51,.34)}}.t img{{display:block;width:100%}}.t .k{{overflow:hidden;position:relative}}.eil{{position:absolute;left:50%;transform:translateX(-50%);background:#000;border-radius:99vw}}'''

def toestel(bron, breed, ipad=False):
    """Telefoon of tablet om een echte opname; breed = breedte van het scherm in pixels."""
    w, h = Image.open(bron).size; r = breed * (.036 if ipad else .135); rand = breed * (.03 if ipad else .027)
    eil = "" if ipad else f'<i class="eil" style="top:{breed*.028:.1f}px;width:{breed*.31:.1f}px;height:{breed*.092:.1f}px"></i>'
    return breed + 2 * rand, breed * h / w + 2 * rand, lambda css: f'<div class="t" style="width:{breed+2*rand:.1f}px;padding:{rand:.1f}px;border-radius:{r+rand:.1f}px;{css}"><div class="k" style="border-radius:{r:.1f}px"><img src="{pathlib.Path(bron).as_uri()}">{eil}</div></div>'

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--allow-file-access-from-files"]); g = b.new_page()
    def maak(html, w, h, doel):
        t = UIT / "_t.html"; t.write_text(f'<!doctype html><meta charset="utf-8"><style>{CSS}body{{width:{w}px;height:{h}px}}</style>{html}', encoding="utf-8")
        g.set_viewport_size({"width": w, "height": h}); g.goto(t.as_uri()); g.evaluate("document.fonts.ready"); g.wait_for_timeout(250)
        doel.parent.mkdir(parents=True, exist_ok=True); i = Image.open(io.BytesIO(g.screenshot())).convert("RGB"); assert i.size == (w, h), i.size; i.save(doel, optimize=True); t.unlink()
    for map_, w, h in (("iphone-6.3", 1206, 2622), ("iphone-6.1", 1179, 2556), ("ipad-13", 2064, 2752)):
        ip = map_ == "ipad-13"
        for n, (s, kop, sub, vl, tk, ac) in enumerate(S, 1):
            if s == "reisplan-light" and not ip: s = "reis-light"   # op iPhone het invulscherm, op iPad past het hele plan in beeld
            f = BRON / map_ / f"{s}.png"
            if not f.exists(): print("ontbreekt", f); continue
            _, _, tel = toestel(f, w * (.70 if ip else .77), ip); maat = w * (.076 if ip else .107)
            maak(f'<style>body{{background:{vl};color:{tk}}}em{{color:{ac}}}</style><div style="position:absolute;left:{w*.07}px;right:{w*.07}px;top:{h*.05}px;text-align:center"><h1 style="font-size:{maat}px">{kop}</h1><p style="font-size:{maat*.42}px">{sub}</p></div>'
                 + tel(f"left:50%;transform:translateX(-50%);top:{h*(.225 if ip else .222)}px"), w, h, UIT / "screenshots/nl-NL" / map_ / f"{n:02d}_{s.split('-')[0]}_{w}x{h}.png")
    for n, s in enumerate(("vrij-light", "bezet-light", "lijst-light"), 1):   # Watch: alleen het scherm, zonder kader
        for x in (s, s.replace("light", "dark")):
            f = BRON / "watch" / f"{x}.png"
            if f.exists():
                i = Image.open(f).convert("RGB"); d = UIT / "screenshots/nl-NL/watch" / f"{n:02d}_{s.split('-')[0]}_{i.width}x{i.height}.png"; d.parent.mkdir(parents=True, exist_ok=True); i.save(d, optimize=True); break
    I = BRON / "iphone-6.3"
    if (I / "vrij-light.png").exists():
        for naam, w, h in (("header", 5244, 2950), ("header", 3840, 1646), ("search", 5244, 2950), ("search", 3840, 2560), ("search", 1920, 1280)):
            bw = min(w * .19, h * .36); _, _, a = toestel(I / "vrij-light.png", bw); _, _, c = toestel(I / "prijzen-light.png", bw); fs = min(w * .062, h * .115)
            maak(f'<style>body{{background:#5B2CC9;color:#fff}}em{{color:#CDF24E}}</style><div style="position:absolute;left:{w*.075}px;top:50%;transform:translateY(-50%);width:{w*.44}px"><div style="display:flex;align-items:center;gap:{fs*.3}px;font:700 {fs*.62}px B"><img src="{ICOON}" style="width:{fs*1.15}px;border-radius:{fs*.26}px;outline:{fs*.03}px solid rgba(255,255,255,.35)">Laadvrij</div><h1 style="font-size:{fs}px;margin-top:{fs*.55}px">Een melding zodra je laadpaal <em>vrij is</em></h1><p style="font-size:{fs*.36}px;margin-top:{fs*.4}px">{"Gratis, zonder reclame en zonder account" if naam == "header" else "Zie status, prijs en drukte van openbare laadpalen"}</p></div>'
                 + c(f"right:{w*.075}px;top:{h*.2}px;transform:rotate(5deg)") + a(f"right:{w*.075+bw*1.02}px;top:{h*.1}px;transform:rotate(-4deg)"), w, h, UIT / "marketing/nl-NL" / f"{naam}_{w}x{h}.png")
    b.close()
