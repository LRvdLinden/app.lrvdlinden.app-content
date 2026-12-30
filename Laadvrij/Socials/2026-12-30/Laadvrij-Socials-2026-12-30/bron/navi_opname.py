"""Paden bovenin wijzen naar de werkmap /home/claude/gif. Neemt de navigatie van de homepage beeld voor beeld op (30 fps) naar nav/."""
import http.server,threading,functools,json
from playwright.sync_api import sync_playwright as P
W='/home/claude/app.lrvdlinden.laadvrij/website'
class H(http.server.SimpleHTTPRequestHandler):
  def translate_path(s,p): return '/home/claude/gif/bron/navi.html' if p.startswith('/navi.html') else W+p.split('?')[0]
  def log_message(s,*a): pass
threading.Thread(target=http.server.ThreadingHTTPServer(('127.0.0.1',8177),H).serve_forever,daemon=True).start()
with P() as p:
  b=p.chromium.launch(); g=b.new_page(viewport={'width':520,'height':530},device_scale_factor=1.862); g.goto('http://127.0.0.1:8177/navi.html'); g.evaluate("document.fonts.ready"); g.wait_for_timeout(500)
  # stukken: (naam, [(bron van, bron tot, duur)]) in seconden; langzamer of sneller afgespeeld zonder haperen
  for naam,delen in (('a',[(0.0,4.25,5.8)]),('b',[(11.2,14.1,3.4),(14.1,15.9,1.2)]),('c',[(25.6,29.2,3.1)])):
    g.evaluate("t=>{const r=document.getElementById('rit');r.toon(t);r.getAnimations({subtree:true}).forEach(a=>a.finish())}",delen[0][0]*1000); g.wait_for_timeout(200); k=0
    if naam=='c': g.add_style_tag(content='#rit canvas{transform:translateY(62px)}')  # vlag onder het paneel uit
    for v,t,d in delen:
      for i in range(round(d*30)):
        g.evaluate("""([t,s])=>{const r=document.getElementById('rit');r.toon(t);r.getAnimations({subtree:true}).forEach(a=>{a.pause();const e=a.effect.getComputedTiming().endTime,c=(+a.currentTime||0)+s;c>=e?a.finish():a.currentTime=c})}""",[(v+(t-v)*i/(d*30))*1000,1000/30])
        g.screenshot(path=f'/home/claude/gif/bron/nav/{naam}{k:03d}.jpg',type='jpeg',quality=93); k+=1
    print(naam,k)
