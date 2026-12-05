# -*- coding: utf-8 -*-
"""Rendert de nagebouwde Splitr-schermen, de App Store-screenshots, Watch-screenshots en promobeelden.
Gebruik: python3 render.py <AppStore-map> <map-ruwe-schermen> <icoon.png>"""
import sys, os, pathlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
import screens as S
import compose as C

OUT, RAW, ICON = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), sys.argv[3]
DEVICES = {
    "iphone-6.3": (402, 874, 3, False, 1206, 2622),
    "iphone-6.1": (393, 852, 3, False, 1179, 2556),
    "ipad-13":    (1032, 1376, 2, True, 2064, 2752),
    "ipad-12.9":  (1024, 1366, 2, True, 2048, 2732),
}
WATCH = [(422, 514), (416, 496), (410, 502)]

def shot(pg, html, w, h, path):
    pg.set_viewport_size({"width": int(w), "height": int(h)})
    pg.set_content(html, wait_until="load")
    pg.evaluate("document.fonts.ready")
    pg.screenshot(path=str(path), clip={"x": 0, "y": 0, "width": w, "height": h})

with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--force-color-profile=srgb"])
    pages = {d: br.new_context(device_scale_factor=d).new_page() for d in (2, 3)}
    for dev, (w, h, dsf, ipad, ow, oh) in DEVICES.items():
        (RAW / dev).mkdir(parents=True, exist_ok=True)
        for name, fn in S.SCREENS:
            shot(pages[dsf], S.page(fn(ipad), w, h, ipad), w, h, RAW / dev / f"{name}.png")
    for dev, (w, h, dsf, ipad, ow, oh) in DEVICES.items():
        d = OUT / "screenshots" / "nl-NL" / dev
        d.mkdir(parents=True, exist_ok=True)
        for i, (name, fn) in enumerate(S.SCREENS):
            html = C.screenshot_page(i, RAW / dev / f"{name}.png", w, h, ipad, ow // dsf, oh // dsf)
            shot(pages[dsf], html, ow / dsf, oh / dsf, d / f"{name}_{ow}x{oh}.png")
    d = OUT / "screenshots" / "nl-NL" / "watch"
    d.mkdir(parents=True, exist_ok=True)
    for ww, wh in WATCH:
        for n, kind in (("01_nog-te-ontvangen", "list"), ("02_afvinken", "bill")):
            shot(pages[2], S.watch_page(kind, ww / 2, wh / 2), ww / 2, wh / 2, d / f"{n}_{ww}x{wh}.png")
    m = OUT / "marketing" / "nl-NL"
    m.mkdir(parents=True, exist_ok=True)
    for fname, (cw, ch, dsf, kind) in C.MARKETING.items():
        shot(pages[dsf], C.marketing_page(kind, cw, ch, RAW, ICON), cw, ch, m / fname)
    br.close()
