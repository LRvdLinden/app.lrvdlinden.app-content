# -*- coding: utf-8 -*-
"""Splitr – nagebouwde app-schermen (HTML) op basis van de SwiftUI-code in de app-repo.
Teksten komen uit Shared/Localizable.xcstrings (nl). Namen en bedragen zijn fictief."""

GREEN = "#0F7A5C"
DEEP = "#0B4D3B"
MINT = "#E2F5EE"
BUBBLE = "#D9F7E6"
WARN = "#A8471A"
BG = "#F2F2F7"
INK = "#111111"
SEC = "#6B6B70"
SEP = "#E3E3E8"
PEOPLE = ["#0F7A5C", "#B4387A", "#2B59C3", "#B45309", "#6D28D9", "#0E7490"]


def svg(path, size, color="currentColor", stroke=True, sw=2.2):
    attrs = (f'fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"'
             if stroke else f'fill="{color}"')
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" {attrs} style="display:block;flex:none">{path}</svg>'


I = {
    "back": '<path d="M15 5l-7 7 7 7"/>',
    "chev": '<path d="M9 6l6 6-6 6"/>',
    "gear": '<circle cx="12" cy="12" r="3.2"/><path d="M19.4 15a1.6 1.6 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.6 1.6 0 0 0-1.8-.3 1.6 1.6 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.6 1.6 0 0 0-1-1.5 1.6 1.6 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.6 1.6 0 0 0 .3-1.8 1.6 1.6 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.6 1.6 0 0 0 1.5-1 1.6 1.6 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.6 1.6 0 0 0 1.8.3H9a1.6 1.6 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.6 1.6 0 0 0 1 1.5 1.6 1.6 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.6 1.6 0 0 0-.3 1.8V9a1.6 1.6 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.6 1.6 0 0 0-1.5 1z"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "check": '<path d="M5 12l5 5 9-10"/>',
    "circle": '<circle cx="12" cy="12" r="9"/>',
    "checkfill": '<circle cx="12" cy="12" r="10"/>',
    "scan": '<path d="M4 8V5a1 1 0 0 1 1-1h3M16 4h3a1 1 0 0 1 1 1v3M20 16v3a1 1 0 0 1-1 1h-3M8 20H5a1 1 0 0 1-1-1v-3"/><path d="M8 9h8M8 12h8M8 15h5"/>',
    "photo": '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="10" r="1.6"/><path d="M21 16l-5-5-8 8"/>',
    "doc": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/>',
    "pencil": '<path d="M4 20h4L19 9l-4-4L4 16z"/>',
    "link": '<path d="M10 14a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-1 1"/><path d="M14 10a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l1-1"/>',
    "chat": '<path d="M4 5h11a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H9l-4 3v-3H4a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z"/><path d="M17 9h3a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2h-1v3l-4-3h-3"/>',
    "share": '<path d="M12 3v12M8 7l4-4 4 4"/><path d="M6 11H5a1 1 0 0 0-1 1v8a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-8a1 1 0 0 0-1-1h-1"/>',
    "copy": '<rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/>',
    "trash": '<path d="M4 7h16M10 11v6M14 11v6M6 7l1 13h10l1-13M9 7V4h6v3"/>',
}


def ic(name, size=20, color="currentColor", sw=2.2):
    return svg(I[name], size, color, True, sw)


CSS = f"""
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{font-family:Inter,-apple-system,sans-serif;-webkit-font-smoothing:antialiased;color:{INK};background:{BG};overflow:hidden}}
.scr{{position:relative;overflow:hidden;background:{BG}}}
.sb{{height:54px;display:flex;align-items:flex-end;justify-content:space-between;padding:0 34px 8px 44px;font:600 17px/1 Inter}}
.sbi{{display:flex;gap:6px;align-items:center}}
.nav{{display:flex;align-items:center;justify-content:space-between;height:44px;padding:0 16px;color:{GREEN};font:500 17px/1 Inter}}
.nav b{{color:{INK};font:600 17px/1 Inter}}
.large{{font:800 34px/1.1 Inter;letter-spacing:-.01em;padding:4px 20px 10px}}
.hdr{{font:500 13px/1 Inter;color:{SEC};padding:22px 36px 8px;display:flex;justify-content:space-between}}
.grp{{background:#fff;border-radius:22px;margin:0 16px;overflow:hidden}}
.row{{display:flex;align-items:center;gap:12px;padding:11px 16px;min-height:52px;border-bottom:1px solid {SEP};margin-left:0}}
.grp .row:last-child{{border-bottom:0}}
.badge{{border-radius:50%;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;flex:none}}
.t{{font:600 16px/1.25 Inter}} .s{{font:400 13px/1.3 Inter;color:{SEC}}}
.amt{{font:700 16px/1 Inter;font-variant-numeric:tabular-nums}}
.foot{{font:400 13px/1.4 Inter;color:{SEC};padding:8px 36px 0}}
.btn{{background:{GREEN};color:#fff;border-radius:16px;height:52px;display:flex;align-items:center;justify-content:center;gap:8px;font:700 17px/1 Inter}}
.pill{{border-radius:18px;height:34px;padding:0 14px;display:flex;align-items:center;font:700 14px/1 Inter}}
.green{{color:{GREEN}}} .warn{{color:{WARN}}}
"""


def badge(letter, ci, size=32):
    return f'<div class="badge" style="width:{size}px;height:{size}px;background:{PEOPLE[ci]};font-size:{size*0.42}px">{letter}</div>'


def status_bar():
    sig = '<svg width="18" height="12" viewBox="0 0 18 12"><rect x="0" y="8" width="3" height="4" rx="1"/><rect x="5" y="5.5" width="3" height="6.5" rx="1"/><rect x="10" y="3" width="3" height="9" rx="1"/><rect x="15" y="0" width="3" height="12" rx="1"/></svg>'
    wifi = '<svg width="17" height="12" viewBox="0 0 17 12"><path d="M8.5 2.5c2.4 0 4.6.9 6.3 2.4l1.2-1.3A10.8 10.8 0 0 0 8.5.7 10.8 10.8 0 0 0 1 3.6l1.2 1.3a9 9 0 0 1 6.3-2.4zm0 3.6c1.4 0 2.7.5 3.7 1.4l1.2-1.3a7.2 7.2 0 0 0-9.8 0l1.2 1.3c1-.9 2.3-1.4 3.7-1.4zm0 3.6c.5 0 .9.2 1.2.5L8.5 11.6 7.3 10.2c.3-.3.7-.5 1.2-.5z"/></svg>'
    bat = '<svg width="27" height="13" viewBox="0 0 27 13"><rect x=".5" y=".5" width="23" height="12" rx="3.5" fill="none" stroke="#111" opacity=".4"/><rect x="2" y="2" width="20" height="9" rx="2"/><path d="M25 4.5v4c.8-.3 1.4-1.1 1.4-2s-.6-1.7-1.4-2z" opacity=".4"/></svg>'
    return f'<div class="sb"><span>9:41</span><span class="sbi">{sig}{wifi}{bat}</span></div>'


def page(body, w, h, ipad=False):
    inner = body
    if ipad:
        inner = f'<div style="width:{min(w, 760)}px;margin:0 auto">{body}</div>'
    return (f'<!doctype html><html lang="nl"><head><meta charset="utf-8"><style>{CSS}</style></head>'
            f'<body><div class="scr" style="width:{w}px;height:{h}px">{status_bar()}{inner}</div></body></html>')


# ---------- schermen ----------

def s_dashboard(ipad):
    debtors = [("M", 2, "Mark", "2 bonnen, oudste 3 dagen", "€ 31,75"),
               ("S", 1, "Sanne", "1 bon, 1 dag open", "€ 18,10"),
               ("T", 3, "Tim", "1 bon, vandaag", "€ 12,40")]
    rows = "".join(
        f'<div class="row">{badge(l, c, 36)}<div style="flex:1"><div class="t">{n}</div><div class="s">{sub}</div></div>'
        f'<span class="amt warn">{a}</span><span style="color:#C7C7CC;margin-left:6px">{ic("circle", 26, "#C7C7CC", 1.8)}</span></div>'
        for l, c, n, sub, a in debtors)
    bills = [("Trattoria Bella", "vr 4 dec · 3 personen", "€ 100,21", "1 van 2 betaald"),
             ("Sushi Sora", "di 1 dec · 4 personen", "€ 96,80", "Iedereen heeft betaald"),
             ("Café de Zwaan", "za 28 nov · 2 personen", "€ 24,80", "Nog niet betaald")]
    brow = "".join(
        f'<div class="row"><div style="flex:1"><div class="t">{t}</div><div class="s">{d}</div></div>'
        f'<div style="text-align:right"><div class="amt">{a}</div><div class="s {"green" if "Iedereen" in st else "warn"}" style="margin-top:3px">{st}</div></div>'
        f'<span style="color:#C7C7CC">{ic("chev", 16, "#C7C7CC")}</span></div>' for t, d, a, st in bills)
    return f"""
<div class="nav" style="justify-content:flex-end">{ic("gear", 24, GREEN, 1.8)}</div>
<div class="large">Splitr</div>
<div style="margin:0 16px;display:flex;flex-direction:column;gap:10px">
  <div style="background:{GREEN};color:#fff;border-radius:22px;padding:18px 20px">
    <div style="font:500 15px/1 Inter;opacity:.9">Nog te ontvangen</div>
    <div style="font:800 40px/1.15 Inter;letter-spacing:-.02em;margin-top:6px">€ 62,25</div>
    <div style="font:500 14px/1 Inter;opacity:.9;margin-top:6px">van 3 personen, 3 bonnen</div>
  </div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">
    <div style="background:#fff;border-radius:20px;padding:14px 16px"><div class="s">Al ontvangen</div><div style="font:800 24px/1.2 Inter;margin-top:4px">€ 112,60</div><div class="s green" style="margin-top:2px">64%</div></div>
    <div style="background:#fff;border-radius:20px;padding:14px 16px"><div class="s">Open bonnen</div><div style="font:800 24px/1.2 Inter;margin-top:4px">2</div><div class="s" style="margin-top:2px">1 concept</div></div>
  </div>
</div>
<div class="hdr"><span>Wie moet je nog betalen</span><span>alle bonnen</span></div>
<div class="grp">{rows}</div>
<div class="hdr"><span>Recente bonnen</span></div>
<div class="grp">{brow}</div>
<div style="position:absolute;left:0;right:0;bottom:0;padding:12px 16px 34px;background:rgba(242,242,247,.94)">
  <div class="btn" style="{'max-width:728px;margin:0 auto' if ipad else ''}">{ic("plus", 20, "#fff", 2.6)}Nieuwe bon</div></div>
"""


def s_add(ipad):
    lines = [("Pizza Margherita", "€ 12,50"), ("Pasta Carbonara", "€ 15,90"), ("Risotto ai funghi", "€ 16,50"),
             ("Fles Chianti", "€ 24,00"), ("Tiramisu 2x", "€ 13,80"), ("Espresso 3x", "€ 8,40")]
    receipt = "".join(f'<div style="display:flex;justify-content:space-between;font:500 14px/1.9 \'IBM Plex Mono\',monospace">'
                      f'<span>{n}</span><span>{p.replace("€ ", "")}</span></div>' for n, p in lines)
    opts = [("scan", "Bon scannen", True), ("photo", "Uit Foto's", False), ("doc", "Bestand of PDF", False), ("pencil", "Handmatig invoeren", False)]
    o = "".join(
        f'<div style="background:{GREEN if main else "#fff"};color:{"#fff" if main else GREEN};border-radius:16px;height:{56 if main else 50}px;'
        f'display:flex;align-items:center;justify-content:center;gap:10px;font:700 17px/1 Inter">{ic(k, 22, "#fff" if main else GREEN, 2)}{t}</div>'
        for k, t, main in opts)
    return f"""
<div class="nav"><span>Annuleer</span><b>Nieuwe bon</b><span style="width:70px"></span></div>
<div style="padding:10px 20px 0;text-align:center">
  <div style="font:800 26px/1.2 Inter">Scan of upload je bon</div>
  <div class="s" style="font-size:15px;margin-top:8px;line-height:1.4">Scan de papieren bon, of kies een foto of PDF van een online bon.</div>
</div>
<div style="margin:22px auto 0;width:{300 if not ipad else 360}px;background:#fff;border-radius:6px;padding:20px 22px;box-shadow:0 10px 30px rgba(0,0,0,.10);transform:rotate(-1.5deg);position:relative">
  <div style="text-align:center;font:700 16px/1.4 'IBM Plex Mono',monospace">TRATTORIA BELLA</div>
  <div style="text-align:center;font:400 12px/1.6 'IBM Plex Mono',monospace;color:{SEC};margin-bottom:10px">04-12-2026 20:41</div>
  {receipt}
  <div style="border-top:1.5px dashed #999;margin-top:8px;padding-top:6px;display:flex;justify-content:space-between;font:700 15px/1.8 'IBM Plex Mono',monospace"><span>TOTAAL</span><span>91,10</span></div>
  <div style="position:absolute;inset:-8px;border:3px solid {GREEN};border-radius:12px"></div>
  <div style="position:absolute;left:-8px;right:-8px;top:46%;height:3px;background:{GREEN};box-shadow:0 0 18px {GREEN}"></div>
</div>
<div style="margin:30px 16px 0;display:flex;flex-direction:column;gap:10px">{o}</div>
<div class="foot" style="text-align:center;padding-top:14px">Alles wordt op je telefoon gelezen.</div>
"""


def s_assign(ipad):
    ppl = [("J", 0, "Jij"), ("S", 1, "Sanne"), ("M", 2, "Mark")]
    items = [("Pizza Margherita", "€ 12,50", [0]), ("Pasta Carbonara", "€ 15,90", [2]),
             ("Risotto ai funghi", "€ 16,50", [1]), ("Fles Chianti", "€ 24,00", [0, 1, 2]),
             ("Tiramisu 2x", "€ 13,80", [0, 2]), ("Espresso 3x", "€ 8,40", [0, 1, 2])]
    rows = ""
    for n, p, who in items:
        chips = "".join(
            (f'<div class="badge" style="width:34px;height:34px;font-size:14px;background:{PEOPLE[c]}">{l}</div>' if i in who else
             f'<div class="badge" style="width:34px;height:34px;font-size:14px;background:#fff;color:{SEC};box-shadow:inset 0 0 0 1.5px #D1D1D6">{l}</div>')
            for i, (l, c, _) in enumerate(ppl))
        shared = f'<div class="s green">Gedeeld door {len(who)}</div>' if len(who) > 1 else ""
        rows += (f'<div class="row" style="align-items:center"><div style="flex:1"><div class="t">{n}</div>{shared}</div>'
                 f'<div style="display:flex;gap:6px;align-items:center"><span class="amt" style="margin-right:6px">{p}</span>{chips}</div></div>')
    return f"""
<div class="nav"><span style="display:flex;align-items:center;gap:2px">{ic("back", 22, GREEN)}Personen</span><b>Wie had wat?</b><span>Volgende</span></div>
<div class="foot" style="padding:10px 32px 4px">Tik de initialen aan van iedereen die een regel had. Gedeelde regels worden gelijk verdeeld.</div>
<div class="hdr"><span>Regels</span></div>
<div class="grp">{rows}</div>
<div class="hdr"><span>Fooi</span></div>
<div class="grp"><div class="row"><span class="t" style="flex:1">Fooi</span>
  <div style="display:flex;background:#EEEEF0;border-radius:9px;padding:2px">
  {"".join(f'<span style="padding:6px 12px;border-radius:7px;font:600 13px/1 Inter;{"background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.12)" if t=="10%" else ""}">{t}</span>' for t in ["Geen","5%","10%","15%"])}</div></div>
  <div class="row"><span class="s" style="flex:1;font-size:14px">De fooi wordt verdeeld naar verhouding van wat ieder had.</span><span class="amt">€ 9,11</span></div></div>
<div class="grp" style="margin-top:16px">
  {"".join(f'<div class="row">{badge(l, c, 30)}<span class="t" style="flex:1">{n}</span><span class="amt">{a}</span></div>' for (l, c, n), a in zip(ppl, ["€ 34,99", "€ 30,05", "€ 35,17"]))}
</div>
"""


def s_share(ipad):
    return f"""
<div class="nav"><span style="display:flex;align-items:center;gap:2px">{ic("back", 22, GREEN)}Verdelen</span><b>Delen</b><span style="font-weight:700">Klaar</span></div>
<div style="margin:8px 16px 0;background:{GREEN};color:#fff;border-radius:22px;padding:16px 20px">
  <div style="font:500 14px/1 Inter;opacity:.9">Trattoria Bella · vr 4 dec</div>
  <div style="font:800 36px/1.2 Inter;letter-spacing:-.02em;margin-top:4px">€ 100,21</div>
  <div style="font:500 14px/1.3 Inter;opacity:.9">€ 91,10 eten en drinken + € 9,11 fooi · jij betaalde</div>
</div>
<div class="hdr"><span>Betaalverzoek per persoon</span></div>
<div class="grp">
  <div class="row">{badge("S", 1)}<div style="flex:1"><div class="t">Sanne <span class="amt" style="margin-left:4px">€ 30,05</span></div><div class="s warn">Nog geen link</div></div>
    <div class="pill" style="background:{GREEN};color:#fff">Maak Tikkie</div></div>
  <div class="row">{badge("M", 2)}<div style="flex:1;min-width:0"><div class="t">Mark <span class="amt" style="margin-left:4px">€ 35,17</span></div><div class="s green" style="display:flex;gap:4px;align-items:center">{ic("check", 13, GREEN, 3)}tikkie.me/pay/7Hq2mPx</div></div>
    <div class="pill" style="border:1.5px solid #CFE3DA;color:{DEEP}">Wijzig</div></div>
</div>
<div class="foot">Iedereen krijgt een eigen link, zo zie je wie betaald heeft. Splitr kopieert het bedrag en opent Tikkie; het verzoek maak je zelf.</div>
<div class="hdr"><span>Bericht voor de groep</span></div>
<div class="grp" style="padding:8px">
  <div style="background:{BUBBLE};border-radius:16px;padding:12px 14px;font:400 15px/1.45 Inter;white-space:pre-line">Trattoria Bella, vr 4 dec
Totaal €100,21 incl. €9,11 fooi.

Sanne €30,05
<span style="color:{DEEP};text-decoration:underline">tikkie.me/pay/Splitr/k3Rt9</span>
Mark €35,17
<span style="color:{DEEP};text-decoration:underline">tikkie.me/pay/7Hq2mPx</span>
Dank jullie!</div>
  <div class="row green" style="font:500 16px/1 Inter;border:0;padding-top:14px">{ic("chat", 22, GREEN, 1.8)}Deel in WhatsApp</div>
</div>
"""


def s_person(ipad):
    return f"""
<div class="nav"><span style="display:flex;align-items:center;gap:2px">{ic("back", 22, GREEN)}Splitr</span><b>Mark</b><span style="width:60px"></span></div>
<div class="grp" style="margin-top:10px;padding:18px;display:flex;gap:16px;align-items:center">{badge("M", 2, 60)}
  <div><div class="s" style="font-size:14px">Moet jou nog betalen</div><div style="font:800 32px/1.2 Inter;color:{WARN}">€ 47,27</div><div class="s">€ 35,17 van € 82,44 betaald</div></div></div>
<div class="hdr"><span>Open bonnen</span></div>
<div class="grp">
  <div class="row"><div style="flex:1"><div class="t">Trattoria Bella</div><div class="s warn">vr 4 dec, 1 dag open</div></div><span class="amt">€ 35,17</span>{ic("circle", 26, "#C7C7CC", 1.8)}</div>
  <div class="row"><div style="flex:1"><div class="t">Café de Zwaan</div><div class="s warn">za 28 nov, 7 dagen open</div></div><span class="amt">€ 12,10</span>{ic("circle", 26, "#C7C7CC", 1.8)}</div>
</div>
<div class="hdr"><span>Betaald</span></div>
<div class="grp"><div class="row"><div style="flex:1"><div class="t">Sushi Sora</div><div class="s green">Betaald di 1 dec 21:14</div></div><span class="amt green">€ 35,17</span>
  <svg width="26" height="26" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10" fill="{GREEN}"/><path d="M7 12l3.5 3.5L17 9" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>
<div class="hdr"><span>Herinnering voor Mark</span></div>
<div class="grp" style="padding:8px">
  <div style="background:{BUBBLE};border-radius:16px;padding:12px 14px;font:400 15px/1.45 Inter;white-space:pre-line">Hoi Mark, je hebt nog €47,27 open bij mij:
Trattoria Bella (4 dec) €35,17
<span style="color:{DEEP};text-decoration:underline">tikkie.me/pay/7Hq2mPx</span>
Café de Zwaan (28 nov) €12,10
Wil je het overmaken? Dank je!</div>
  <div class="row green" style="font:500 16px/1 Inter;padding-top:14px">{ic("chat", 22, GREEN, 1.8)}Stuur herinnering in WhatsApp</div>
  <div class="row green" style="font:500 16px/1 Inter">{ic("copy", 22, GREEN, 1.8)}Kopieer bericht</div>
</div>
<div class="grp" style="margin-top:16px"><div class="row green" style="font:500 16px/1 Inter">{ic("check", 22, GREEN, 2)}Markeer alles als betaald</div></div>
"""


def s_payapp(ipad):
    apps = [("Tikkie", "Nederland, werkt met elke bank", True), ("ING", "Betaalverzoek in de ING-app", False),
            ("Rabobank", "Betaalverzoek in de Rabo App", False), ("ABN AMRO", "Betaalverzoek in de ABN AMRO-app", False),
            ("bunq", "Betaalverzoek in de bunq-app", False), ("KBC", "België, betaalverzoek in KBC Mobile", False),
            ("Belfius", "België, betaalverzoek in Belfius Mobile", False), ("Andere app of link", "Bijvoorbeeld Wero of je eigen betaallink", False)]
    rows = "".join(f'<div class="row"><div style="flex:1"><div class="t" style="font-weight:500">{n}</div><div class="s">{s}</div></div>'
                   f'{ic("check", 22, GREEN, 2.6) if sel else ""}</div>' for n, s, sel in apps)
    return f"""
<div class="nav"><span style="display:flex;align-items:center;gap:2px">{ic("back", 22, GREEN)}Instellingen</span><b>Betaalapp</b><span style="width:90px"></span></div>
<div class="hdr" style="padding-top:14px"><span>Betaalverzoeken</span></div>
<div class="grp">{rows}</div>
<div class="grp" style="margin-top:16px"><div class="row"><div style="flex:1"><div class="t" style="font-weight:500">Eigen link per persoon</div><div class="s">Zo zie je wie al betaald heeft</div></div>
  <div style="width:51px;height:31px;border-radius:16px;background:#34C759;position:relative"><div style="position:absolute;right:2px;top:2px;width:27px;height:27px;border-radius:50%;background:#fff;box-shadow:0 2px 4px rgba(0,0,0,.2)"></div></div></div></div>
<div class="foot">Splitr opent alleen de app en kopieert het bedrag. Het verzoek maak je zelf; Splitr logt nergens in.</div>
"""


def s_delete(ipad):
    bills = [("Trattoria Bella", "vr 4 dec · 3 personen", "€ 100,21"), ("Sushi Sora", "di 1 dec · 4 personen", "€ 96,80"),
             ("Café de Zwaan", "za 28 nov · 2 personen", "€ 24,80"), ("Pizzeria Napoli", "vr 20 nov · 5 personen", "€ 132,50"),
             ("Brasserie Mout", "za 14 nov · 2 personen", "€ 58,30")]
    rows = ""
    for i, (t, d, a) in enumerate(bills):
        inner = (f'<div style="display:flex;align-items:center;gap:12px;flex:1;{"transform:translateX(-90px)" if i == 2 else ""}">'
                 f'<div style="flex:1"><div class="t">{t}</div><div class="s">{d}</div></div><span class="amt">{a}</span>'
                 f'{ic("chev", 16, "#C7C7CC")}</div>')
        swipe = (f'<div style="position:absolute;right:0;top:0;bottom:0;width:90px;background:#FF3B30;color:#fff;display:flex;flex-direction:column;'
                 f'align-items:center;justify-content:center;gap:4px;font:500 13px/1 Inter">{ic("trash", 20, "#fff", 2)}Verwijder</div>') if i == 2 else ""
        rows += f'<div class="row" style="position:relative;overflow:hidden">{inner}{swipe}</div>'
    sheet = f"""
<div style="position:absolute;inset:0;background:rgba(0,0,0,.28)"></div>
<div style="position:absolute;left:{10 if not ipad else 0}px;right:{10 if not ipad else 0}px;bottom:34px;{'max-width:560px;margin:0 auto;' if ipad else ''}display:flex;flex-direction:column;gap:8px">
  <div style="background:rgba(250,250,252,.97);border-radius:16px;overflow:hidden;text-align:center">
    <div style="padding:16px 18px 12px"><div style="font:600 14px/1.3 Inter;color:{SEC}">Deze bon verwijderen?</div>
    <div class="s" style="margin-top:4px">De verdeling en wie betaald heeft worden van al je apparaten verwijderd.</div></div>
    <div style="border-top:1px solid {SEP};padding:17px;font:500 19px/1 Inter;color:#FF3B30">Verwijder</div></div>
  <div style="background:#fff;border-radius:16px;padding:17px;text-align:center;font:600 19px/1 Inter;color:{GREEN}">Annuleer</div>
</div>"""
    return f"""
<div class="nav"><span style="display:flex;align-items:center;gap:2px">{ic("back", 22, GREEN)}Splitr</span><span></span></div>
<div class="large">Alle bonnen</div>
<div style="margin:0 16px 8px;background:#E3E3E8;border-radius:11px;height:38px;display:flex;align-items:center;padding:0 10px;color:{SEC};font:400 17px/1 Inter;gap:6px">
  <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="{SEC}" stroke-width="2.4" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/></svg>Zoek</div>
<div class="hdr"><span>December</span></div>
<div class="grp">{rows}</div>
{sheet}
"""


SCREENS = [
    ("01_dashboard", s_dashboard),
    ("02_bon-scannen", s_add),
    ("03_wie-had-wat", s_assign),
    ("04_tikkie-per-persoon", s_share),
    ("05_per-persoon", s_person),
    ("06_betaalapp", s_payapp),
    ("07_verwijderen", s_delete),
]

HEADLINES = [
    ("Zie wie je nog moet betalen", "Alle bonnen samen, in één overzicht"),
    ("Scan, foto of PDF", "Ook online bonnen; alles wordt op je telefoon gelezen"),
    ("Tik aan wie wat had", "Gedeeld gelijk verdeeld, fooi naar verhouding"),
    ("Een eigen Tikkie per persoon", "Splitr kopieert het bedrag en zet de link in het bericht"),
    ("Herinneren met één tik", "Per persoon alles open, betaald en een bericht"),
    ("Tikkie, je bank of bunq", "Ook ING, Rabobank, ABN AMRO, KBC en Belfius"),
    ("Opruimen wanneer je wilt", "Bonnen en personen verwijderen"),
]


# ---------- Apple Watch (zonder rand, alleen het scherm) ----------
WCSS = """*{box-sizing:border-box;margin:0;padding:0}html,body{background:#000;color:#fff;font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased;overflow:hidden}
.w{background:#000;overflow:hidden;position:relative}.cell{background:#222224;border-radius:18px;margin:0 6px 6px;padding:10px 14px}"""


def watch_page(kind, w, h):
    # logische maat ≈ helft van de pixels
    top = f'<div style="display:flex;justify-content:space-between;align-items:center;padding:12px 16px 6px"><span style="font:700 17px/1 Inter;color:{"#3FBF94"}">{"Splitr" if kind == "list" else "‹ Trattoria"}</span><span style="font:600 15px/1 Inter">9:41</span></div>'
    if kind == "list":
        body = (f'<div class="cell" style="background:transparent;padding:4px 14px 10px"><div style="font:400 13px/1.2 Inter;color:#AEAEB2">Nog te ontvangen</div>'
                f'<div style="font:700 26px/1.2 Inter;color:#3FBF94">€ 62,25</div></div>'
                + "".join(f'<div class="cell"><div style="font:600 16px/1.25 Inter">{t}</div><div style="font:400 14px/1.3 Inter;color:#AEAEB2">{a}</div></div>'
                          for t, a in [("Trattoria Bella", "€ 65,22"), ("Café de Zwaan", "€ 12,10"), ("Pizzeria Napoli", "€ 26,50")]))
    else:
        rows = [("S", 1, "Sanne", "€ 30,05", False), ("M", 2, "Mark", "€ 35,17", True)]
        body = "".join(
            f'<div class="cell" style="display:flex;align-items:center;gap:10px"><div class="b" style="width:26px;height:26px;border-radius:50%;background:{PEOPLE[c]};display:flex;align-items:center;justify-content:center;font:700 13px/1 Inter">{l}</div>'
            f'<div style="flex:1"><div style="font:600 16px/1.25 Inter">{n}</div><div style="font:400 13px/1.3 Inter;color:#AEAEB2">{a}</div></div>'
            + ('<svg width="24" height="24" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10" fill="#3FBF94"/><path d="M7 12l3.5 3.5L17 9" fill="none" stroke="#000" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
               if paid else '<svg width="24" height="24" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5" fill="none" stroke="#8E8E93" stroke-width="2"/></svg>')
            + '</div>' for l, c, n, a, paid in rows)
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{WCSS}</style></head><body><div class="w" style="width:{w}px;height:{h}px">{top}{body}</div></body></html>'
