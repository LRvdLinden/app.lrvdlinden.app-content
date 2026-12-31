#!/usr/bin/env python3
"""Maakt de Apple Watch-beelden: echte opname in een Ultra 3 (kast en band zoals bij Pasr), met kop en regel erboven.
  python3 AppStore/tools/watch.py <map met opnames van toestel watch-ultra> <uitvoermap>
Maat 422 x 514, de maat van Apple Watch Ultra 3 in App Store Connect. Zet er ook grote versies (1688 x 2056) bij in <uitvoermap>/groot."""
import io, pathlib, sys
from PIL import Image
from playwright.sync_api import sync_playwright
W = pathlib.Path(__file__).resolve().parents[2]; BRON, UIT = (pathlib.Path(a).resolve() for a in sys.argv[1:3])
F = (W / "website/assets/fonts").as_uri()
PAARS, PERZIK, INKT, LIMOEN, LILA, NACHT = ("#5B2CC9", "#fff", "#CDF24E"), ("#FFE6D1", "#1C1533", "#9A3F00"), ("#1C1533", "#fff", "#CDF24E"), ("#CDF24E", "#1C1533", "#5B2CC9"), ("#E2D8FB", "#1C1533", "#5B2CC9"), ("#120C24", "#fff", "#CDF24E")
# opname, bestandsnaam, kop, regel eronder, kleuren
S = [("vrij-light", "vrij", "Is je paal <em>vrij?</em>", "Kijk op je pols", PAARS),
     ("ritstrook-light", "navigatie", "Elke afslag <em>op je pols</em>", "Met rijstroken en aankomsttijd", LIMOEN),
     ("ritwaarschuwing-light", "file", "File? Dat zie je <em>op tijd</em>", "Ook ongevallen en open bruggen", PERZIK),
     ("ritstart-light", "naarhuis", "Start de route <em>naar huis</em>", "Of naar je werk en je laadpaal", LILA),
     ("ritlijst-light", "hierna", "Zie wat er <em>hierna</em> komt", "Je volgende afslagen op een rij", INKT),
     ("riter-light", "aankomst", "Je bent er, <em>vlag uit</em>", "Je iPhone rekent de route", LIMOEN),
     ("groep-light", "groep", "Je straat <em>in één lijst</em>", "Al je vaste palen bij elkaar", LILA)]
CSS = f'''@font-face{{font-family:B;src:url({F}/bricolage.woff2);font-weight:200 800}}@font-face{{font-family:G;src:url({F}/figtree.woff2);font-weight:300 900}}
*{{box-sizing:border-box}}body{{margin:0;width:1688px;height:2056px;overflow:hidden;position:relative;font-family:G}}
.kop{{position:absolute;left:60px;right:60px;top:74px;text-align:center}}h1{{font:700 176px/1 B;letter-spacing:-.035em;margin:0;text-wrap:balance}}h1 em{{font-style:normal}}p{{margin:34px 0 0;font-size:84px;font-weight:600;line-height:1.15}}
.u3{{position:absolute;left:50%;top:430px;width:1688px;height:2056px;transform:translateX(-50%) scale(.86);transform-origin:50% 0}}.u3>*{{position:absolute}}
.band{{left:20%;width:60%;background:repeating-linear-gradient(180deg,rgba(255,255,255,.06) 0 .4%,transparent .4% 1.1%),repeating-linear-gradient(90deg,rgba(0,0,0,.12) 0 .6%,transparent .6% 1.6%),linear-gradient(90deg,#1B2340,#2C3866 50%,#1B2340)}}
.band.t{{top:11.2%;height:8%;border-radius:26px 26px 0 0}}.band.b{{top:82%;height:40%}}
.lug{{left:18%;width:64%;height:5%;border-radius:14px;background:linear-gradient(90deg,#77726A,#D9D3C6 22%,#A6A094 50%,#D9D3C6 78%,#77726A);box-shadow:inset 0 0 0 1px rgba(0,0,0,.25)}}.lug.t{{top:15%}}.lug.b{{bottom:15%}}
.case{{left:15%;right:15%;top:18%;bottom:18%;border-radius:21%/17.5%;background:linear-gradient(135deg,#E6E1D6,#BDB7AA 18%,#8C877C 45%,#C9C4B8 70%,#77726A);box-shadow:0 40px 90px rgba(28,21,51,.42),inset 0 0 0 3px rgba(255,255,255,.55),inset 0 -12px 24px rgba(0,0,0,.35)}}
.rim{{left:16.9%;right:16.9%;top:18.6%;bottom:18.6%;border-radius:19%/15.5%;background:linear-gradient(135deg,#D8D2C5,#9C978B 50%,#C3BDB0);box-shadow:inset 0 0 0 2px rgba(0,0,0,.25)}}
.scr{{left:18.6%;right:18.6%;top:19.4%;bottom:19.4%;border-radius:18%/14.5%;background:#000;overflow:hidden;box-shadow:0 0 0 6px #050505}}.scr img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.guard{{right:12.4%;top:33%;width:3.2%;height:30%;border-radius:0 48px 48px 0;background:linear-gradient(90deg,#8C877C,#D6D0C3 55%,#8C877C)}}
.crown{{right:9.6%;top:36.5%;width:4.2%;height:11%;border-radius:12px;background:repeating-linear-gradient(180deg,#6E695F 0 4px,#CFC9BC 4px 8px);box-shadow:inset -8px 0 8px rgba(0,0,0,.4)}}
.side{{right:12.2%;top:55%;width:2.8%;height:9%;border-radius:0 24px 24px 0;background:linear-gradient(90deg,#8C877C,#CFC9BC)}}
.action{{left:12.4%;top:30%;width:2.8%;height:14%;border-radius:24px 0 0 24px;background:linear-gradient(90deg,#E2581A,#FF7A2E 60%,#C94A12)}}'''
def klok(f):
    """Zet de klok op 09:41, net als op de iPhone-beelden. De simulator van de Watch kan dat zelf niet."""
    i = Image.open(f).convert("RGB"); w, h = i.size; a = i.load(); y0, y1 = int(h * .07), int(h * .155)
    wit = [(x, y) for y in range(y0, y1) for x in range(int(w * .3), w) if min(a[x, y]) > 200]
    if not wit: return i, None
    l, r, t, o = min(x for x, _ in wit), max(x for x, _ in wit), min(y for _, y in wit), max(y for _, y in wit)
    for y in range(t - 3, o + 4):
        for x in range(l - 4, min(w, r + 5)): a[x, y] = a[l - 6, y]
    return i, (l / w, r / w, t / h, o / h)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--allow-file-access-from-files"]); g = b.new_page(viewport={"width": 1688, "height": 2056})
    (UIT / "groot").mkdir(parents=True, exist_ok=True)
    for n, (s, naam, kop, sub, (vl, tk, ac)) in enumerate(S, 1):
        t = UIT / "_t.html"; schoon, vak = klok(BRON / (s + ".png")); schoon.save(UIT / "_s.png"); tijd = ""
        if vak:
            l, r, bo, on = vak; midden = l < .5; plek = f"left:{(l + r) * 50:.2f}%;transform:translate(-50%,-50%)" if midden else f"right:{(1 - r) * 100:.2f}%;transform:translateY(-50%)"
            tijd = f'<b style="position:absolute;{plek};top:{(bo + on) * 50:.2f}%;font:500 {(on - bo) * 1258 * 1.39:.0f}px/1 Inter,Roboto,sans-serif;color:#fff;letter-spacing:.01em">09:41</b>'
        t.write_text(f'<!doctype html><meta charset="utf-8"><style>{CSS}body{{background:{vl};color:{tk}}}em{{color:{ac}}}</style><div class="kop"><h1>{kop}</h1><p>{sub}</p></div><div class="u3"><i class="band t"></i><i class="band b"></i><i class="lug t"></i><i class="lug b"></i><i class="guard"></i><i class="crown"></i><i class="side"></i><i class="action"></i><i class="case"></i><i class="rim"></i><div class="scr"><img src="{(UIT / "_s.png").as_uri()}">{tijd}</div></div>', encoding="utf-8")
        g.goto(t.as_uri()); g.evaluate("document.fonts.ready"); g.wait_for_timeout(200); t.unlink()
        i = Image.open(io.BytesIO(g.screenshot())).convert("RGB"); assert i.size == (1688, 2056)
        i.save(UIT / "groot" / f"{n:02d}_{naam}_1688x2056.png", optimize=True); i.resize((422, 514), Image.LANCZOS).save(UIT / f"{n:02d}_{naam}_422x514.png", optimize=True)
    b.close(); (UIT / "_s.png").unlink()
