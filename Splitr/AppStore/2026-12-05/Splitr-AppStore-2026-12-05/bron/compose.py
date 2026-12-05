# -*- coding: utf-8 -*-
"""Opmaak van de App Store-screenshots (kop + toestelrand) en promobeelden in de Splitr-huisstijl."""
import base64, pathlib
from screens import HEADLINES

MINT = "#D9F7E6"
MARKETING = {
    "header_5244x2950.png": (2622, 1475, 2, "header"),
    "header_3840x1646.png": (1920, 823, 2, "header"),
    "search_5244x2950.png": (2622, 1475, 2, "search"),
    "search_3840x2560.png": (1920, 1280, 2, "search"),
    "search_1920x1280.png": (960, 640, 2, "search"),
}

def data_uri(path):
    return "data:image/png;base64," + base64.b64encode(pathlib.Path(path).read_bytes()).decode()

BASE_CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased;overflow:hidden}
.bg{position:relative;overflow:hidden;background:linear-gradient(160deg,#16936F 0%,#0F7A5C 45%,#0A5A44 100%)}
.ghost{position:absolute;border-radius:50%;background:rgba(217,247,230,.08)}
.dev{position:absolute;background:#1B1C20;box-shadow:0 30px 80px rgba(0,0,0,.35),inset 0 0 0 1.5px #44464d}
.dev img{display:block}
.island{position:absolute;background:#000;border-radius:999px}
"""

def device(img_uri, w, h, s, ipad, left, top, rot=0, z=1):
    sw, sh = w * s, h * s
    b = (16 if ipad else 10) * s / (0.78 if ipad else 0.74)
    r = (18 if ipad else 55) * s
    island = "" if ipad else f'<div class="island" style="width:{124*s}px;height:{36*s}px;left:{b+(sw-124*s)/2}px;top:{b+11*s}px"></div>'
    return (f'<div class="dev" style="left:{left}px;top:{top}px;width:{sw+2*b}px;height:{sh+2*b}px;padding:{b}px;'
            f'border-radius:{r+b}px;transform:rotate({rot}deg);z-index:{z}">'
            f'<img src="{img_uri}" style="width:{sw}px;height:{sh}px;border-radius:{r}px">{island}</div>')

def ghosts(cw, ch):
    return "".join(f'<div class="ghost" style="left:{x*cw}px;top:{y*ch}px;width:{d*cw}px;height:{d*cw}px"></div>'
                   for x, y, d in ((-.25, -.08, .7), (.62, .55, .8)))

def screenshot_page(i, raw_path, w, h, ipad, cw, ch):
    title, sub = HEADLINES[i]
    s = 0.78 if ipad else 0.74
    b = (16 if ipad else 10)
    dev_w, dev_h = w * s + 2 * b, h * s + 2 * b
    left = (cw - dev_w) / 2
    top = ch - dev_h - (44 if ipad else 22)
    tsize, ssize = (56, 26) if ipad else (31, 15.5)
    ttop = 70 if ipad else 52
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{BASE_CSS}
    .t{{position:absolute;left:{cw*0.07}px;right:{cw*0.07}px;top:{ttop}px;text-align:center;color:#fff}}
    .t h1{{font:800 {tsize}px/1.12 Inter;letter-spacing:-.015em}}
    .t p{{font:500 {ssize}px/1.35 Inter;color:rgba(255,255,255,.82);margin-top:{tsize*0.3}px}}
    </style></head><body><div class="bg" style="width:{cw}px;height:{ch}px">{ghosts(cw, ch)}
    <div class="t"><h1>{title}</h1><p>{sub}</p></div>
    {device(data_uri(raw_path), w, h, s, ipad, left, top)}
    </div></body></html>"""

def marketing_page(kind, cw, ch, raw_dir, icon_path):
    raw = pathlib.Path(raw_dir) / "iphone-6.3"
    shots = [data_uri(raw / f) for f in ("03_wie-had-wat.png", "01_dashboard.png", "04_tikkie-per-persoon.png")]
    W, H = 402, 874
    ratio = cw / ch
    if ratio > 2:
        s = ch * 0.80 / H; cx, top = cw * 0.70, ch * 0.10
    elif ratio > 1.6:
        s = ch * 0.74 / H; cx, top = cw * 0.69, ch * 0.13
    else:
        s = ch * 0.64 / H; cx, top = cw * 0.665, ch * 0.17
    b = 10 * s / 0.74
    dw = W * s + 2 * b
    gap = dw * 0.78
    phones = (device(shots[0], W, H, s * 0.9, False, cx - dw / 2 - gap, top + ch * 0.06, -6, 1)
              + device(shots[2], W, H, s * 0.9, False, cx - dw / 2 + gap + dw * 0.1, top + ch * 0.06, 6, 1)
              + device(shots[1], W, H, s, False, cx - dw / 2, top, 0, 2))
    tx = cw * 0.06
    tw = cx - dw / 2 - gap - tx - cw * 0.02
    base = min(ch * 0.075, tw * 0.13)
    tagline = "De rekening eerlijk delen, tot op de cent." if kind == "header" else "Scan de bon. Tik aan wie wat had."
    sub = ("Scan de bon, tik aan wie wat had en stuur iedereen een eigen Tikkie. Splitr houdt bij wie al betaald heeft."
           if kind == "header" else "Eerlijk verdeeld, met een eigen Tikkie per persoon en bijhouden wie betaald heeft.")
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{BASE_CSS}
    .tx{{position:absolute;left:{tx}px;width:{tw}px;top:50%;transform:translateY(-50%);color:#fff}}
    .brand{{display:flex;align-items:center;gap:{base*0.45}px;margin-bottom:{base*0.55}px}}
    .brand img{{width:{base*1.7}px;height:{base*1.7}px;border-radius:{base*1.7*0.2237}px;box-shadow:0 {base*0.2}px {base*0.6}px rgba(0,0,0,.3)}}
    .brand span{{font:800 {base*1.25}px/1 Inter;letter-spacing:-.02em}}
    h1{{font:800 {base}px/1.1 Inter;color:{MINT};letter-spacing:-.015em}}
    p{{font:500 {base*0.42}px/1.45 Inter;color:rgba(255,255,255,.85);margin-top:{base*0.4}px}}
    </style></head><body><div class="bg" style="width:{cw}px;height:{ch}px">{ghosts(cw, ch)}
    <div class="tx"><div class="brand"><img src="{data_uri(icon_path)}"><span>Splitr</span></div><h1>{tagline}</h1><p>{sub}</p></div>
    {phones}</div></body></html>"""
