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
"""Winkelteksten van Paalvinder in het Nederlands en Engels; schrijft AppStore/metadata (indeling van fastlane deliver).  python3 AppStore/tools/teksten.py"""
import pathlib
M = pathlib.Path(__file__).resolve().parents[1] / 'metadata'; S = 'https://hectometerpaal.lrvdlinden.app'
URL = dict(support_url='https://lrvdlinden.app/contact', marketing_url=S, privacy_url=S + '/privacy')
X = {'nl-NL': dict(
name='Paalvinder: hectometerpaal', subtitle='Weet altijd waar je staat',
promotional_text='Pech langs de weg? Zie meteen bij welke hectometerpaal je bent en lees dat voor aan 112. Ook zonder bereik. Gratis, zonder reclame en zonder account.',
keywords='snelweg,pech,file,verkeer,locatie,112,a1,n-weg,kilometer,wegnummer,bord,ongeval,route,gps',
description='''Paalvinder laat zien bij welke hectometerpaal je bent: de weg, de rijbaan en het getal op het groene bordje. Zo vertel je bij pech of een ongeval precies waar je staat.

WAAR BEN IK
• Het bord springt mee terwijl je rijdt
• Alle 160.000 palen langs A-wegen, N-wegen en provinciale wegen zitten in de app, dus dit werkt ook zonder bereik
• Deel je plek met één tik

HULP BIJ PECH
• Lees voor wat er in beeld staat: weg, rijbaan, paal en plaats
• Bel met één tik 112 of Rijkswaterstaat
• Zie in drie stappen hoe je veilig wacht

VERKEER OP JE WEG
• Zie files, ongevallen, dichte rijstroken en open bruggen, met de afstand erbij
• Zie op rijkswegen ook de drukte en de matrixborden
• Blader per 100 meter en zoek op weg, paal of plaats

MELDINGEN DIE JIJ KIEST
• Volg een hele weg of een vast traject, op de dagen en tijden dat jij rijdt
• Kies zelf waarvoor je een seintje krijgt

OOK ZONDER DE APP TE OPENEN
• Apple Watch: je paal op je pols
• Widgets met je paal en je wegen
• Siri: “Bij welke paal ben ik in Paalvinder”

JOUW LOCATIE BLIJFT BIJ JOU
• Het zoeken gebeurt op je toestel. Je locatie gaat niet naar onze server
• Geen account, geen reclame en geen tracking

GOED OM TE WETEN
• De app werkt alleen in Nederland
• Bij een fout in de gegevens of zwakke gps kan een paal afwijken. Zie je het bordje zelf staan, ga dan daarop af
• Paalvinder is geen app van de overheid. De palen en snelheden zijn open data van Rijkswaterstaat, het verkeer is open data van NDW''',
release_notes='Dit is de eerste versie van Paalvinder.'),
'en-US': dict(
name='Paalvinder: hectometerpaal', subtitle='Dutch roadside marker finder',
promotional_text='Broken down in the Netherlands? See which roadside marker you are at and read it out to 112. Works offline. Free, no ads, no account.',
keywords='highway,breakdown,traffic,netherlands,location,emergency,112,kilometre,motorway,accident,road,sign',
description='''Paalvinder shows which Dutch hectometre marker you are at: the road, the carriageway and the number on the green sign. If you break down or have an accident, you can tell exactly where you are. The app itself is in Dutch.

WHERE AM I
• The sign updates as you drive
• All 160,000 markers along Dutch A roads, N roads and provincial roads are in the app, so it also works offline
• Share your spot with one tap

HELP WHEN YOU BREAK DOWN
• Read out what is on the screen: road, carriageway, marker and place
• Call 112 or Rijkswaterstaat with one tap
• See how to wait safely in three steps

TRAFFIC ON YOUR ROAD
• See traffic jams, accidents, closed lanes and open bridges, with the distance to each
• On national roads, also see how busy it is and the signs above the road
• Browse every 100 metres and search by road, marker or place

ALERTS YOU CHOOSE
• Follow a whole road or a regular stretch, on the days and times you drive
• Choose what you want to be alerted about

WITHOUT OPENING THE APP
• Apple Watch: your marker on your wrist
• Widgets with your marker and your roads

YOUR LOCATION STAYS WITH YOU
• The search runs on your device. Your location is not sent to our server
• No account, no ads and no tracking

GOOD TO KNOW
• The app only works in the Netherlands and is in Dutch
• A marker can be off when the data is wrong or GPS is weak. If you can see the sign itself, go by that
• Paalvinder is not a government app. Markers and speed limits are open data from Rijkswaterstaat, traffic is open data from NDW''',
release_notes='This is the first version of Paalvinder.')}
GRENS = dict(name=30, subtitle=30, promotional_text=170, description=4000, release_notes=4000)
def schrijf(p, t): p.parent.mkdir(parents=True, exist_ok=True); p.write_text(t.strip() + '\n', encoding='utf8')
for loc, d in X.items():
    for k, t in {**d, **URL}.items():
        assert len(t) <= GRENS.get(k, 9999), (loc, k, len(t)); schrijf(M / loc / f'{k}.txt', t)
    assert len(d['keywords'].encode()) <= 100, (loc, len(d['keywords'].encode()))
schrijf(M / 'copyright.txt', '© 2027 Léon van der Linden'); schrijf(M / 'primary_category.txt', 'NAVIGATION'); schrijf(M / 'secondary_category.txt', 'TRAVEL')
R = M / 'review_information'
for k, t in dict(first_name='Léon', last_name='van der Linden', email_address='TODO: Léon vult e-mailadres in App Store Connect in', phone_number='TODO: Léon vult telefoonnummer in App Store Connect in', demo_required='false').items(): schrijf(R / f'{k}.txt', t)
notes = '''WHAT THE APP DOES
Paalvinder is a free app for drivers in the Netherlands. Dutch roads have a small green sign every 100 metres (a "hectometerpaal"). Emergency services ask for the number on it. The app shows the nearest sign, so people can say where they are. The app is in Dutch only.

HOW TO TEST
No login is required.
1. Open the app and go through the five welcome screens with "Verder". The fourth asks whether you want notifications ("Zet meldingen aan" or "Nu niet"). On the last screen tap "Gebruik mijn locatie" (use my location) or "Nu niet" (not now).
2. The app needs a location on a Dutch numbered road. In the simulator or with a simulated location, use 52.18402, 6.00900. The tab "Nu" then shows A1 Re 86,5.
3. Without that location: open the tab "Kaart" (map), type "A1 86,5" in the search field and tap the result. All details of that marker appear.
4. On "Nu", tap "Hulp" (help) to see the text to read out and the call buttons. Please do not call 112 for testing; iOS asks for confirmation before any call.
5. Tab "Meldingen" (alerts): live incidents. "Heel Nederland" shows the whole country. "Mijn wegen" lets you follow a road and turn on notifications. "Stuur een testmelding" sends a test push.
6. Apple Watch: open Paalvinder on the Watch to see the marker at your wrist.

EXPECTED EMPTY STATES
- Outside the Netherlands, or away from a numbered road, the sign shows a question mark and the app says so. This is not an error.
- Live traffic needs an internet connection. The markers work offline.
- At quiet times there may be few incidents.

DATA SOURCES
Roads, markers and speed limits: open data of Rijkswaterstaat. Traffic: open data of NDW. Map: MapKit. The app is independent and not affiliated with any government body. This is stated in the description and the sources are listed in the app.

PERMISSIONS
- Location while using the app: to find the nearest marker. The lookup runs on the device and the location is not sent to our server. Without permission, search and map still work.
- Notifications: asked after the user taps "Zet meldingen aan" in the welcome screens or turns alerts on later. They are optional. Our server then stores a random number, the push token and the chosen roads.

PURCHASES
None. No ads.

OTHER
- The app may ask for a rating at a calm moment, at most once a week, with requestReview.
- Settings has a link to the developer's website.'''
nl = '''Vertaling voor Léon, niet uploaden.

WAT DE APP DOET
Paalvinder is gratis en bedoeld voor automobilisten in Nederland. Langs Nederlandse wegen staat elke 100 meter een groen bordje. Hulpdiensten vragen naar het getal daarop. De app toont het dichtstbijzijnde bordje. De app is alleen in het Nederlands.

TESTEN
Inloggen is niet nodig.
1. Open de app en ga met "Verder" door de vijf welkomstschermen. Het vierde vraagt of je meldingen wilt. Tik op het laatste scherm op "Gebruik mijn locatie" of "Nu niet".
2. De app heeft een plek op een genummerde Nederlandse weg nodig. Gebruik in de simulator 52.18402, 6.00900. Het tabblad Nu toont dan A1 Re 86,5.
3. Zonder die plek: open Kaart, zoek op "A1 86,5" en tik op het resultaat.
4. Tik op Nu op "Hulp" voor de tekst en de belknoppen. Bel 112 niet als test.
5. Meldingen: actuele gebeurtenissen. "Heel Nederland" toont alles. Bij "Mijn wegen" volg je een weg. "Stuur een testmelding" stuurt een proefbericht.
6. Apple Watch: open Paalvinder op de Watch.

LEGE SCHERMEN
Buiten Nederland of naast een genummerde weg staat er een vraagteken op het bord en zegt de app dat. Verkeer heeft internet nodig, de palen niet. Op rustige momenten zijn er weinig meldingen.

BRONNEN
Palen, wegen en snelheden: Rijkswaterstaat. Verkeer: NDW. Kaart: MapKit. De app staat los van de overheid.

TOESTEMMINGEN
Locatie tijdens gebruik: het zoeken gebeurt op het toestel. Meldingen: nadat iemand op "Zet meldingen aan" tikt of ze later aanzet. De server bewaart dan een willekeurig nummer, de pushcode en de gekozen wegen.

AANKOPEN
Geen. Geen reclame.'''
assert len(notes) <= 4000, len(notes); schrijf(R / 'notes.txt', notes); schrijf(R / 'notes-nl.txt', nl)
schrijf(M / 'privacy/privacy-policy-nl.txt', f'''Privacy van Paalvinder

Paalvinder heeft geen account, geen reclame en geen tracking.

Je locatie blijft op je toestel. De app zoekt daar zelf de dichtstbijzijnde hectometerpaal. Voor verkeer vraagt de app alleen de gegevens op van de weg waar je bent of die je bekijkt.

Zet je meldingen aan, dan bewaren we een willekeurig nummer, de wegen en trajecten die je kiest, de soort meldingen, je app-versie en de code waarmee Apple de melding bezorgt. Die code gaat ook naar stats.lrvdlinden.app, onze eigen server, voor bericht over een nieuwe versie. Zet je meldingen uit, dan wissen we je wegen meteen. Gebruik je de app 200 dagen niet, dan gaat alles vanzelf weg.

Kaarten komen van Apple. Apple ontvangt je IP-adres en het deel van de kaart dat je bekijkt.

Vragen? Ga naar https://lrvdlinden.app/contact. De volledige verklaring staat op {S}/privacy.''')
schrijf(M / 'privacy/privacy-policy-en.txt', f'''Privacy of Paalvinder

Paalvinder has no account, no ads and no tracking.

Your location stays on your device. The app finds the nearest marker there. For traffic, the app only requests data for the road you are on or looking at.

If you turn on alerts, we store a random number, the roads and stretches you choose, the types of alerts, your app version and the code Apple uses to deliver the alert. That code also goes to stats.lrvdlinden.app, our own server, to tell you about a new version. If you turn alerts off, we delete your roads immediately. If you do not use the app for 200 days, everything is deleted automatically.

Maps come from Apple. Apple receives your IP address and the part of the map you view.

Questions? Go to https://lrvdlinden.app/contact. The full statement (in Dutch) is at {S}/privacy.''')
for loc, d in X.items(): print(loc, {k: len(v) for k, v in d.items()})
print('reviewnotities', len(notes))
