#!/usr/bin/env python3
"""Rendert uitleg.html. Proef: render.py frames 0 1.5 ... | film: render.py film <map>"""
import os,pathlib,shutil,subprocess,sys
from concurrent.futures import ProcessPoolExecutor
from playwright.sync_api import sync_playwright
D=pathlib.Path(__file__).resolve().parent; FPS=30; N=45*FPS; EIND=40*FPS
def neem(werk):
    versie,lijst=werk
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--allow-file-access-from-files']); g=b.new_page(viewport={'width':1080,'height':1350}); g.on('pageerror',lambda e:print('FOUT',e))
        g.goto((D/'uitleg.html').as_uri()+f'?stil&versie={versie}'); g.evaluate('klaar')
        for t,doel in lijst: g.evaluate(f'render({t})'); g.screenshot(path=str(doel))
        b.close()
def main():
    if sys.argv[1]=='frames':
        m=D.parent/'kijk/f'; shutil.rmtree(m,ignore_errors=True); m.mkdir(parents=True); neem(('nu',[(float(t),m/f'{float(t):05.2f}.png') for t in sys.argv[2:]])); return
    uit=pathlib.Path(sys.argv[2]); uit.mkdir(parents=True,exist_ok=True); W=D.parent/'beelden'; shutil.rmtree(W,ignore_errors=True)
    for v in ('nu','appstore'): (W/v).mkdir(parents=True)
    alles=[('nu',[(i/FPS,W/'nu'/f'{i:04d}.png') for i in range(k,min(k+150,N))]) for k in range(0,N,150)]+[('appstore',[(i/FPS,W/'appstore'/f'{i:04d}.png') for i in range(EIND,N)])]
    with ProcessPoolExecutor(2) as e: list(e.map(neem,alles))
    for i in range(EIND): os.link(W/'nu'/f'{i:04d}.png',W/'appstore'/f'{i:04d}.png')
    for v in ('nu','appstore'):
        subprocess.run(['ffmpeg','-y','-v','error','-framerate',str(FPS),'-i',str(W/v/'%04d.png'),'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','slow','-crf','17','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',str(uit/f'laadvrij-uitleg-{v}.mp4')],check=True)
if __name__=='__main__': main()
