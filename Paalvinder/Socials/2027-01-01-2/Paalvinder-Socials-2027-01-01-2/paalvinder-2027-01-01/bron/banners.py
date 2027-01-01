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
"""Maakt de banners, de story en de omslag van de reel in ../nl.  python3 banners.py"""
import pathlib
from playwright.sync_api import sync_playwright
H = pathlib.Path(__file__).resolve().parent; W = H.parents[2] / 'web/assets'; UIT = H.parent / 'nl'
a = lambda p: (W / p).as_uri()
F = ''.join(f'@font-face{{font-family:O;font-weight:{w};src:url({a(f"fonts/overpass-{w}.woff2")})}}' for w in (600, 800, 900))
CSS = f'''<!doctype html><meta charset="utf-8"><style>{F}*{{margin:0;padding:0;box-sizing:border-box}}body{{position:relative;overflow:hidden;background:#00703C;color:#fff;font-family:O}}h1{{font-weight:900;line-height:1;letter-spacing:-.015em}}h1 em{{font-style:normal;color:#FFC917;display:block}}p{{font-weight:600;line-height:1.28}}.x{{position:absolute}}
.merk{{display:flex;align-items:center;gap:22px;font-weight:900;font-size:48px}}.merk img{{width:118px;margin:-13px -10px -13px -12px}}.merk span{{padding-top:10px}}.tel{{background:#10181A;padding:15px;border-radius:80px}}.tel img{{display:block;width:100%;border-radius:66px}}
.zin{{background:#fff;color:#1F2625;border-radius:34px;padding:32px 36px 24px;box-shadow:0 24px 50px rgba(0,30,16,.35)}}.zin b{{display:block;font-weight:800;font-size:40px;line-height:1.25}}.zin i{{font-style:normal;font-weight:600;font-size:28px;color:#4B5552;display:block;margin-bottom:6px}}.zin mark{{background:#FFC917;color:inherit;border-radius:8px;padding:6px 8px 0}}
.weg{{left:0;right:0;bottom:0;background:#2E3432;border-top:14px solid #3DBE76}}.weg u{{position:absolute;top:44px;width:110px;height:12px;background:#fff}}.bd{{display:flex;gap:20px}}.bd img{{height:92px;display:block}}
.bord{{background:#00703C;color:#fff;border-radius:60px;padding:22px;text-align:center}}.bord div{{border:12px solid #fff;border-radius:44px}}.bord b{{font-weight:800;display:block;font-size:430px;line-height:1;padding-top:70px}}</style>'''
merk = f'<div class="merk"><img src="{a("icoon.svg")}"><span>Paalvinder</span></div>'
knop = f'<div class="bd"><img src="{a("app-store-nl.svg")}"><img src="{a("android-knop.svg")}"></div>'
zin = '<i>Lees dit voor aan 112</i><b>Ik ben op de <mark>A1</mark>, <mark>rechterrijbaan</mark>, hectometerpaal <mark>86,5</mark>.</b>'
weg = lambda h: f'<div class="x weg" style="height:{h}px">' + ''.join(f'<u style="left:{x}px"></u>' for x in range(40, 1080, 230)) + '</div>'
tel = lambda css: f'<div class="x tel" style="{css}"><img src="{(H / "nu.png").as_uri()}"></div>'
B = {
 'instagram-facebook-post-1080x1080.png': (1080, 1080, weg(120) + tel('left:600px;top:86px;width:430px') + f'<div class="x" style="left:66px;top:66px">{merk}</div><h1 class="x" style="left:66px;top:226px;width:530px;font-size:98px">Weet altijd <em>waar je staat</em></h1><p class="x" style="left:66px;top:546px;width:480px;font-size:37px">Ook zonder bereik, met alle 160.000 hectometerpalen</p><div class="x" style="left:66px;top:726px">{knop.replace("<img","<img style=height:78px")}</div><p class="x" style="left:66px;top:838px;font-size:33px;font-weight:800">hectometerpaal.lrvdlinden.app</p>'),
 'instagram-facebook-post-1080x1350.png': (1080, 1350, weg(150) + tel('left:540px;top:470px;width:480px') + f'<div class="x" style="left:70px;top:70px">{merk}</div><h1 class="x" style="left:70px;top:218px;width:940px;font-size:128px">Weet altijd <em>waar je staat</em></h1><p class="x" style="left:70px;top:520px;width:420px;font-size:40px">Ook zonder bereik, met alle 160.000 hectometer&shy;palen</p><div class="x zin" style="left:70px;top:770px;width:600px">{zin}</div><div class="x" style="left:70px;top:1046px;"><div class="bd" style="gap:18px"><img src="{a("app-store-nl.svg")}" style="height:74px"><img src="{a("android-knop.svg")}" style="height:74px"></div></div><p class="x" style="left:70px;top:1136px;font-size:31px;font-weight:800">hectometerpaal.lrvdlinden.app</p>'),
 'story-1080x1920.png': (1080, 1920, weg(330) + '<div class="x" style="left:0;right:0;top:0;height:1428px;overflow:hidden">' + tel('left:265px;top:700px;width:550px') + '</div>' + f'<div class="x" style="left:0;right:0;top:266px;display:grid;justify-items:center">{merk}</div><h1 class="x" style="left:40px;right:40px;top:400px;text-align:center;font-size:118px">Weet altijd <em>waar je staat</em></h1><div class="x zin" style="left:150px;top:1200px;width:780px">{zin}</div><div class="x" style="left:0;right:0;top:1462px;display:grid;justify-items:center">{knop}</div>'),
 'reel-cover-1080x1920.png': (1080, 1920, '<style>body{background:#FFC917;color:#1F2625}h1 em{color:#C8102E}</style>' + weg(480) + f'<h1 class="x" style="left:40px;right:40px;top:430px;text-align:center;font-size:136px">Pech langs <em>de snelweg?</em></h1><p class="x" style="left:0;right:0;top:726px;text-align:center;font-size:54px;font-weight:800">Weet jij waar je staat?</p><i class="x" style="left:330px;top:1200px;width:30px;height:232px;background:#8E9491"></i><i class="x" style="left:720px;top:1200px;width:30px;height:232px;background:#8E9491"></i><div class="x bord" style="left:200px;top:850px;width:680px"><div style="height:380px"><b style="font-size:330px;padding-top:62px">?</b></div></div>'),
}
with sync_playwright() as p:
    b = p.chromium.launch(args=['--allow-file-access-from-files'])
    for n, (w, h, html) in B.items():
        t = H / '_t.html'; t.write_text(CSS + f'<style>body{{width:{w}px;height:{h}px}}</style>' + html, encoding='utf8')
        g = b.new_page(viewport={'width': w, 'height': h}); g.goto(t.as_uri()); g.evaluate('document.fonts.ready'); g.wait_for_timeout(300); g.screenshot(path=str(UIT / n)); t.unlink()
    b.close()
