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
"""Maakt de reel, de GIF en de omslag van WeerZo uit film.html en omslag.html (opzet als bij Routevrij en Paalvinder).
python3 render.py              alles maken in ./uit
python3 render.py proef 3 7    losse beelden op 3 en 7 seconden in /tmp/proef (beide formaten)
De schermbeelden in a/ komen van https://weerzo.lrvdlinden.app (390x844, deviceScaleFactor 3): python3 schermen.py"""
import os, pathlib, subprocess, sys
from playwright.sync_api import sync_playwright
H = pathlib.Path(__file__).resolve().parent; UIT = H / 'uit'; UIT.mkdir(exist_ok=True); FPS = 30
CHROME = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
VID = [('weerzo-reel.mp4', '', 1920), ('weerzo-reel-4x5.mp4', '&kort', 1350)]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME, args=['--allow-file-access-from-files', '--no-sandbox'])
    for naam, q, h in VID:
        g = b.new_page(viewport={'width': 1080, 'height': h}); g.goto((H / 'film.html').as_uri() + '?render' + q); g.evaluate('document.fonts.ready'); g.wait_for_timeout(800)
        if len(sys.argv) > 1:
            pathlib.Path('/tmp/proef').mkdir(exist_ok=True)
            for t in sys.argv[2:]: g.evaluate(f'zet({t})'); g.screenshot(path=f'/tmp/proef/{h}-{float(t):05.1f}.png')
            continue
        f = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-color_range', 'tv', '-vf', 'scale=in_range=pc:out_range=tv', '-c:a', 'aac', '-b:a', '64k', '-movflags', '+faststart', str(UIT / naam)], stdin=subprocess.PIPE)
        for i in range(int(g.evaluate('DUUR') * FPS)): g.evaluate(f'zet({i / FPS})'); f.stdin.write(g.screenshot(type='jpeg', quality=95))
        f.stdin.close(); f.wait(); print(naam, f.returncode)
    if len(sys.argv) == 1:
        g = b.new_page(viewport={'width': 1080, 'height': 1920}); g.goto((H / 'omslag.html').as_uri()); g.evaluate('document.fonts.ready'); g.wait_for_timeout(800)
        g.screenshot(path=str(UIT / 'weerzo-reel-cover.jpg'), type='jpeg', quality=92); print('weerzo-reel-cover.jpg')
    b.close()
if len(sys.argv) == 1:
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(UIT / VID[1][0]), '-vf', 'fps=15,scale=540:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128:stats_mode=diff[p];[b][p]paletteuse=dither=none:diff_mode=rectangle', '-loop', '0', str(UIT / 'weerzo-reel.gif')], check=True)
    print('weerzo-reel.gif')
