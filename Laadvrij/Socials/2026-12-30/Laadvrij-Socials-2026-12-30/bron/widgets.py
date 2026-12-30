"""Echte Homey-widgets uit de app in het Nederlands, met voorbeelddata."""
import json,sys,datetime
from playwright.sync_api import sync_playwright as P
L='/home/claude/app.lrvdlinden.laadvrij/homey/'
nl=json.load(open(L+'locales/nl.json'))
g=lambda m:(datetime.datetime.now(datetime.timezone.utc)-datetime.timedelta(minutes=m)).isoformat()
p=lambda i,n,v,t,kw,pr,m=5:dict(id=str(i),naam=n,vrij=v,totaal=t,kw=kw,prijs=pr,gewijzigd=g(m),beschikbaar=True,link='x',wacht=False)
A=[p(1,'Lindelaan 12',1,2,11,.37),p(2,'Beukstraat 3',0,2,11,.42,40)]
G=[A[0],p(3,'Parkweg 40',2,2,11,.42),A[1],p(4,'Esdoornplein',0,2,22,.35)]
with P() as pw:
  b=pw.chromium.launch()
  for w,d,dk in (('mijn_paal',{'palen':A},False),('groep',{'naam':'Mijn straat','bekend':True,'palen':G,'vrijePalen':2,'aantal':4},True)):
    s=b.new_page(viewport={'width':360,'height':700},device_scale_factor=2.5)
    s.on('pageerror',lambda e:print(w,e))
    s.goto('file://'+L+f'widgets/{w}/public/index.html')
    s.evaluate("""([nl,d,dk])=>{ if(dk)document.documentElement.classList.add('homey-dark-mode');
     const st=document.createElement('style');st.textContent="@font-face{font-family:G;src:url(file:///home/claude/gif/bron/a/figtree.woff2);font-weight:300 900}body,.stand{font-family:G!important}body{background:"+(dk?'#2A2A2C':'#fff')+"!important}.op{animation:none!important}";document.head.append(st);
     window.vraag=[];onHomeyReady({__:(k,x)=>{let v=k.split('.').reduce((a,c)=>a&&a[c],nl);if(typeof v!=='string')return k;for(const q in x||{})v=v.split('__'+q+'__').join(x[q]).split('{{'+q+'}}').join(x[q]);return v},getDeviceIds:()=>['1','2'],getSettings:()=>({}),getWidgetInstanceId:()=>'x',api:(m,u)=>{vraag.push(m+u);return Promise.resolve(d)},ready(){},setHeight(){},on(){},hapticFeedback(){},popup(){}})}""",[nl,d,dk])
    s.wait_for_timeout(700); print(w,s.evaluate("vraag"),s.evaluate("document.body.innerText")); h=s.evaluate("Math.ceil(document.getElementById('root').getBoundingClientRect().height)")
    s.screenshot(path=f'/home/claude/gif/bron/a/w_{w}.png',clip=dict(x=0,y=0,width=360,height=h))
