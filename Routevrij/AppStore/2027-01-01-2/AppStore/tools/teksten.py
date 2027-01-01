#!/usr/bin/env python3
"""Winkelteksten van Routevrij in het Nederlands en Duits; schrijft AppStore/metadata (indeling van fastlane deliver).  python3 AppStore/tools/teksten.py"""
import pathlib, sys
W = pathlib.Path(__file__).resolve().parents[2]; M = W / "AppStore/metadata"; sys.path.insert(0, str(W / "tools"))
from teksten import T
S = "https://routevrij.lrvdlinden.app"
LOC = {"nl": "nl-NL", "de": "de-DE"}
X = {"nl": dict(
name="Routevrij: navigatie & verkeer", subtitle="Navigeren zonder volger",
promotional_text="Navigeer met stem, rijstroken en live verkeer. Zonder account, zonder reclame en zonder tracking. Je route bewaren we niet. Gratis.",
keywords="gps,route,kaart,file,privacy,auto,fiets,wandelen,rijstrook,flitser,snelweg,omleiding,parkeren,reis",
description="""Routevrij wijst je de weg en vergeet waar je was. Je navigeert met stem, rijstroken en live verkeer, zonder account, zonder reclame en zonder tracking.

NAVIGEREN
• Rijd naar elk adres in Europa, met stem en rijstroken
• Kies uit hooguit drie routes en vermijd snelwegen, tol of veerponten
• Zet tot negen stops erbij en sleep ze in de goede volgorde
• Vul Thuis en Werk in en vertrek met één tik
• Navigeer ook op de fiets of te voet
• Geef op hoe laat je er wilt zijn en krijg een herinnering als je weg moet

OM DE FILE HEEN
• Zie files, ongevallen, wegwerk en open bruggen
• Scheelt een andere weg minstens 3 minuten, dan stelt Routevrij die voor of rijdt om
• Meld zelf een file, ongeval of stilstaande auto en zie wat anderen melden
• Gebruik Meerijden als je de weg kent en toch waarschuwingen wilt

ALS JE ER BENT
• Bewaar waar je auto staat en loop er later zo naar terug
• Vind parkeergarages bij je bestemming, in Nederland ook met vrije plekken als die bekend zijn

OOK ZONDER DE APP TE OPENEN
• Je rit op je toegangsscherm en in de Dynamic Island
• Elke afslag op je Apple Watch, met een tik op je pols
• Knoppen voor het Bedieningspaneel, vanaf iOS 18
• Siri: “Navigeer naar huis met Routevrij”
• CarPlay: navigeer op het scherm van je auto en zeg waar je heen wilt

GOED OM TE WETEN
• Live verkeer is er in Nederland, in Vlaanderen en op Duitse snelwegen. In Wallonië en Brussel zijn die gegevens niet vrij beschikbaar
• Flitspalen en trajectcontroles werken alleen in Nederland en staan uit tot jij ze aanzet
• In Zwitserland kan een app die voor flitsers waarschuwt al op je telefoon een probleem zijn. Verwijder Routevrij voordat je erheen rijdt
• Verkeersborden gaan altijd voor. Navigeren met het scherm uit gebruikt je locatie en kost extra batterij
• Voor een nieuwe route, verkeer en meldingen heb je internet nodig
• De app is er in het Nederlands, Duits, Frans en Engels
• Rijd je elektrisch? Onze app Laadvrij toont ook laadpalen

PRIVACY
Thuis, werk, favorieten, ritten en je parkeerplek staan alleen op je toestel. Voor een route en het verkeer gaat je plek naar onze server, zonder toestelcode. Die bewaren we niet. De kaart en het zoeken komen van Apple. Meld je iets op de weg, dan bewaren we het soort, de plek, de richting en de tijd hooguit 24 uur, met een code die elke dag verandert. In de app zie je bij Jouw privacy precies wat je telefoon verlaat.

Meer apps van de ontwikkelaar: https://lrvdlinden.app""",
release_notes="""De eerste versie van Routevrij. Navigeren zonder account, zonder reclame en zonder tracking.

• stem, rijstroken en live verkeer
• tot drie routes, met stops
• Meerijden zonder route, en ook fietsen en lopen
• zelf melden wat je op de weg ziet
• je rit op het toegangsscherm, in de Dynamic Island en op je Apple Watch
• in het Nederlands, Duits, Frans en Engels"""),
"de": dict(
name="Routevrij: Navi ohne Tracking", subtitle="Stimme, Fahrstreifen, Verkehr",
promotional_text="Navigiere mit Stimme, Fahrstreifen und Live-Verkehr. Ohne Konto, ohne Werbung und ohne Tracking. Deine Route speichern wir nicht. Kostenlos.",
keywords="navigation,gps,route,karte,stau,datenschutz,auto,fahrrad,autobahn,umleitung,parken,routenplaner,maut",
description="""Routevrij zeigt dir den Weg und vergisst, wo du warst. Du navigierst mit Stimme, Fahrstreifen und Live-Verkehr, ohne Konto, ohne Werbung und ohne Tracking.

NAVIGIEREN
• Fahr zu jeder Adresse in Europa, mit Stimme und Fahrstreifen
• Wähle aus bis zu drei Routen und meide Autobahnen, Maut oder Fähren
• Füge bis zu neun Stopps hinzu und zieh sie in die richtige Reihenfolge
• Trag Zuhause und Arbeit ein und fahr mit einem Tipp los
• Navigiere auch mit dem Rad oder zu Fuß
• Gib an, wann du da sein willst, und lass dich erinnern, wenn du losmusst

UM DEN STAU HERUM
• Sieh Staus, Unfälle, Baustellen und offene Brücken
• Spart ein anderer Weg mindestens 3 Minuten, schlägt Routevrij ihn vor oder fährt um
• Melde selbst einen Stau, einen Unfall oder ein stehendes Auto und sieh, was andere melden
• Nutze Mitfahren, wenn du den Weg kennst und trotzdem gewarnt werden willst

WENN DU DA BIST
• Merke dir, wo dein Auto steht, und lauf später einfach zurück
• Finde in den Niederlanden Parkhäuser am Ziel, mit freien Plätzen, wenn sie bekannt sind

AUCH OHNE DIE APP ZU ÖFFNEN
• Deine Fahrt auf dem Sperrbildschirm und in der Dynamic Island
• Jedes Abbiegen auf deiner Apple Watch, mit einem Tippen am Handgelenk
• Tasten für das Kontrollzentrum, ab iOS 18
• Siri: „Navigiere nach Hause mit Routevrij“
• CarPlay: Navigiere auf dem Bildschirm deines Autos und sag, wohin du möchtest

GUT ZU WISSEN
• Live-Verkehr gibt es auf deutschen Autobahnen, in den Niederlanden und in Flandern. Auf anderen deutschen Straßen sind diese Daten nicht frei verfügbar
• In Deutschland warnt die App nicht vor Blitzern, denn das ist verboten. Nur in den Niederlanden kannst du sie einschalten
• In der Schweiz kann schon das Mitführen einer App mit Blitzerwarnung für andere Länder ein Problem sein. Lösche Routevrij, bevor du dorthin fährst
• Verkehrsschilder gehen immer vor. Navigieren mit ausgeschaltetem Bildschirm nutzt deinen Standort und braucht mehr Akku
• Für eine neue Route, Verkehr und Meldungen brauchst du Internet
• Die App gibt es auf Deutsch, Niederländisch, Französisch und Englisch

DATENSCHUTZ
Zuhause, Arbeit, Favoriten, Fahrten und dein Parkplatz liegen nur auf deinem Gerät. Für Route und Verkehr geht dein Standort an unseren Server, ohne Gerätekennung. Wir speichern ihn nicht. Karte und Suche kommen von Apple. Meldest du etwas auf der Straße, speichern wir Art, Ort, Richtung und Zeit höchstens 24 Stunden, mit einem Code, der sich täglich ändert. In der App siehst du unter Deine Privatsphäre genau, was dein Handy verlässt.

Weitere Apps des Entwicklers: https://lrvdlinden.app""",
release_notes="""Die erste Version von Routevrij. Navigieren ohne Konto, ohne Werbung und ohne Tracking.

• Stimme, Fahrstreifen und Live-Verkehr
• bis zu drei Routen, mit Stopps
• Mitfahren ohne Route, auch mit dem Rad und zu Fuß
• selbst melden, was du auf der Straße siehst
• deine Fahrt auf dem Sperrbildschirm, in der Dynamic Island und auf der Apple Watch
• auf Deutsch, Niederländisch, Französisch und Englisch""")}
def zet(p, t): f = M / p; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(t.strip() + "\n", encoding="utf-8")
fout = []
for t, l in LOC.items():
    x = X[t]; pad = S + ("/" if t == "nl" else f"/{t}/")
    for k, v in (x | dict(support_url=pad + "support/", marketing_url=pad, privacy_url=pad + "privacy/")).items():
        zet(f"{l}/{k}.txt", v)
        mx = dict(name=30, subtitle=30, promotional_text=170, description=4000, release_notes=4000).get(k)
        if mx and len(v) > mx: fout.append((t, k, len(v)))
    n = len(x["keywords"].encode()); print(t, {k: len(x[k]) for k in ("name", "subtitle", "promotional_text", "description")}, "keywords", n)
    if n > 100: fout.append((t, "keywords", n))
    # privacytekst voor Apple: zelfde tekst als de site, zonder de stukken over Android en de website
    p = T[t]["p"]; houd = [0, 1, 2, 3, 4, 7, 8, 9, 12];
    zet(f"privacy/privacy-policy-{t}.txt", f"{T[t]['pt']} (iPhone, iPad, Apple Watch)\n{T[t]['pd']}\n\n" + "\n\n".join(f"{p[i][0]}\n{p[i][1]}" + (" https://lrvdlinden.app/contact" if i == 12 else "") for i in houd))
zet("copyright.txt", "© 2027 Léon van der Linden"); zet("primary_category.txt", "NAVIGATION"); zet("secondary_category.txt", "TRAVEL")
print("FOUT", fout) if fout else print("alle lengtes goed")
