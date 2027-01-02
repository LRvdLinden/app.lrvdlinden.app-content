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
"""Maakt de echte schermbeelden voor de reel in a/ van de live site (mobiel 390x844, deviceScaleFactor 3).
python3 schermen.py [https://weerzo.lrvdlinden.app]   (of lokaal: php -S 127.0.0.1:8095 -t web tools/dev_router.php en http://127.0.0.1:8095)
Let op: de kaarten c01 (tips), c06 (fietswind) en c16 (Stookwijzer) zijn op volgorde van de site; kijk na een wijziging aan de site of de nummers nog kloppen."""
import os, sys, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright
U = sys.argv[1] if len(sys.argv) > 1 else 'https://weerzo.lrvdlinden.app'; A = pathlib.Path(__file__).resolve().parent / 'a'
CHROME = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
INIT = "try{localStorage.setItem('weerzo_consent',JSON.stringify({choice:'all',at:new Date().toISOString(),v:1}));localStorage.setItem('wz.kaart',JSON.stringify('ja'))}catch(e){}"
VERBERG = '#site-cookie-btn,.toestemming,#site-consent,.laadbalk{display:none!important}'
KAARTEN = {1: 'c01', 6: 'c06', 16: 'c16'}
def jpg(png, naam): Image.open(png).convert('RGB').save(A / naam, quality=90); os.remove(png)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
    c = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=3, is_mobile=True, has_touch=True, locale='nl-NL', timezone_id='Europe/Amsterdam',
        user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1')
    c.add_init_script(INIT); g = c.new_page()
    g.goto(U + '/weer/apeldoorn', wait_until='networkidle', timeout=60000); g.add_style_tag(content=VERBERG); g.wait_for_timeout(4000)
    g.screenshot(path='/tmp/p_home.png'); jpg('/tmp/p_home.png', 'p_home.jpg')
    g.add_style_tag(content='.tabbalk{display:none!important}')
    g.evaluate("document.querySelectorAll('section.kaart').forEach((e,i)=>e.dataset.n=i)")
    for i, naam in KAARTEN.items():
        el = g.locator(f'section.kaart[data-n="{i}"]'); el.scroll_into_view_if_needed(); g.wait_for_timeout(500); el.screenshot(path=str(A / f'{naam}.png'))
    g.goto(U + '/radar', wait_until='networkidle', timeout=60000); g.add_style_tag(content=VERBERG); g.wait_for_timeout(5000)
    g.screenshot(path='/tmp/p_radar.png'); jpg('/tmp/p_radar.png', 'p_radar.jpg')
    g.get_by_role('button', name='+24 uur', exact=True).first.click(); g.wait_for_timeout(5000)
    g.screenshot(path='/tmp/p_r24.png'); jpg('/tmp/p_r24.png', 'p_r24.jpg')
    b.close()
print('klaar:', A)
