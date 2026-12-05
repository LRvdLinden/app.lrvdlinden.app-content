# -*- coding: utf-8 -*-
"""Schrijft de teksten van het Splitr App Store-pakket (alleen nl-NL; review-notities in het Engels met NL-kopie)."""
import pathlib, sys
A = pathlib.Path(sys.argv[1])
def w(rel, text):
    p = A / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text.strip() + "\n", encoding="utf-8")

w("metadata/copyright.txt", "© 2026 LRvdLinden")
w("metadata/primary_category.txt", "FINANCE")
w("metadata/secondary_category.txt", "FOOD_AND_DRINK")
n = "metadata/nl-NL/"
w(n + "name.txt", "Splitr: Bon delen")
w(n + "subtitle.txt", "Rekening eerlijk verdelen")
w(n + "promotional_text.txt", "Scan de bon, tik aan wie wat had en stuur iedereen een eigen Tikkie. Splitr houdt bij wie al betaald heeft, tot op de cent.")
w(n + "keywords.txt", "tikkie,betaalverzoek,restaurant,uit eten,splitsen,fooi,groep,kassabon,vrienden,afrekenen,bunq")
w(n + "support_url.txt", "https://splitr.lrvdlinden.app/support")
w(n + "marketing_url.txt", "https://splitr.lrvdlinden.app")
w(n + "privacy_url.txt", "https://splitr.lrvdlinden.app/privacy")
w(n + "description.txt", """
Uit eten met vrienden? Splitr verdeelt de rekening eerlijk, tot op de cent. Scan de bon, tik aan wie wat had en stuur iedereen een eigen betaalverzoek.

• Scan, foto of PDF: scan een papieren bon of open een foto of PDF van een online bon. Splitr leest elke regel op je telefoon zelf.
• Tik aan wie wat had: gedeelde gerechten worden gelijk verdeeld, de fooi naar verhouding van wat ieder had.
• Een eigen Tikkie per persoon: Splitr kopieert het bedrag en opent Tikkie of je bankapp (ING, Rabobank, ABN AMRO, bunq, KBC of Belfius). Terug in Splitr plak je de link met één tik bij de goede persoon.
• Eén bericht voor de groep: met ieders bedrag en eigen link, te delen via WhatsApp of elke andere app.
• Bijhouden wie betaald heeft: vink betalingen af en zie op het dashboard wat nog openstaat, over al je bonnen samen.
• Per persoon: alle open bonnen van iemand, alles in één keer afvinken of een herinnering sturen.
• Herinneringen: een melding op je eigen telefoon als iemand na een paar dagen nog niet betaald heeft.
• Opruimen: bonnen verwijderen, of iemand uit één bon of uit al je bonnen halen.
• Apple Watch en widget: zie in één oogopslag wat je nog moet ontvangen en vink af vanaf je pols.
• Delen-extensie: deel een bon direct vanuit Mail of Safari met Splitr.
• Gesynchroniseerd via iCloud, zonder account. Vergrendel de app als je wilt met Face ID.

Privacy: Splitr verzamelt geen gegevens. Er is geen account, geen eigen server, geen reclame en geen tracking. Je bonnen staan alleen in je eigen iCloud. Splitr logt nergens in: het betaalverzoek maak je zelf in je eigen app.

Splitr is gratis en gemaakt voor Nederland en België. Tikkie is een merk van ABN AMRO; Splitr is daar niet aan verbonden.

Meer apps van de ontwikkelaar vind je op lrvdlinden.app.
""")
w(n + "release_notes.txt", """
Eerste versie van Splitr.
• Bon scannen, of een foto of PDF van een online bon toevoegen
• Aantikken wie wat had, fooi eerlijk naar verhouding
• Een eigen Tikkie of betaalverzoek per persoon, met ING, Rabobank, ABN AMRO, bunq, KBC of Belfius
• Dashboard met wat nog openstaat en overzicht per persoon met herinneringen
• Bonnen en personen verwijderen
• Apple Watch, widget en iCloud-sync zonder account
""")

w("metadata/privacy/privacy-policy-nl.txt", """
Privacyverklaring Splitr
Laatst bijgewerkt op 5 december 2026

Splitr is een app van LRvdLinden. Splitr verzamelt geen persoonsgegevens: geen account, geen eigen server, geen analyse en geen reclame.

Bonnen lezen: Splitr leest de tekst van een bon op je eigen toestel, met de tekstherkenning van Apple. Foto's, scans en PDF's worden nergens naartoe gestuurd.

Opslag: je bonnen, de namen die je invoert en wie betaald heeft staan in de privé-iCloud van je eigen Apple-account, zodat ze op je iPhone, iPad en Apple Watch staan. LRvdLinden kan er niet bij. Zet je iCloud voor Splitr uit, dan blijft alles alleen op je toestel.

Delen en betaalverzoeken: het groepsbericht verstuur je zelf, via de app die jij kiest. Splitr maakt geen verbinding met Tikkie, bunq of je bank en logt nergens in. Na een betaalverzoek kijkt Splitr alleen óf er een link op het klembord staat; de inhoud wordt pas gelezen als je zelf op Plakken tikt.

Meldingen: herinneringen zijn lokale meldingen op je eigen toestel. Er wordt niets naar anderen gestuurd.

Face ID: als je de app vergrendelt, regelt iOS het ontgrendelen. Splitr krijgt geen gezichtsgegevens.

Vragen: https://splitr.lrvdlinden.app/support
""")

notes_en = """
WHAT THE APP DOES
Splitr splits a restaurant bill from a receipt. The user scans a paper receipt (or adds a photo or PDF of an online receipt), taps who had which line, adds a tip, and shares one message with the group containing everyone's amount and their own payment link. Splitr then keeps track of who has paid. The app is in Dutch and made for the Netherlands and Belgium.

HOW TO TEST
1. Launch the app. A short welcome screen (first launch only) explains the app; tap through it and optionally enter your name.
2. On the dashboard tap "Nieuwe bon" (New receipt). Choose "Bon scannen" to scan a paper receipt with the camera, "Uit Foto's" for a photo, "Bestand of PDF" for a PDF, or "Handmatig invoeren" to type lines yourself. Any restaurant receipt works; without a receipt use "Handmatig invoeren" and add a few lines (e.g. "Pizza 12,50", "Pasta 15,90").
3. Check the lines and tap "Volgende". Add one or two people (e.g. "Sanne", "Mark").
4. On "Wie had wat?" tap the initials of who had each line. Choose a tip (Geen/5%/10%/15%) and tap "Volgende".
5. On the share screen each person has "Maak Tikkie". It opens a sheet that copies the amount; its "Open Tikkie" button opens Tikkie (or its App Store page). Tikkie is not needed: paste any https link (e.g. https://example.com/pay) in the sheet's link field and tap "Klaar". The link then appears in the group message, which can be copied or shared via WhatsApp or the share sheet.
6. Tick the circle next to a person to mark them as paid. Return to the dashboard to see "Nog te ontvangen" (still to receive) and "Wie moet je nog betalen" (who still owes you). Tap a person to see their receipts and a reminder message.
7. Deleting: swipe left on a receipt on the dashboard or in "Alle bonnen" and tap "Verwijder", or tap "Verwijder bon" at the bottom of a receipt and confirm with "Verwijder". To remove a person, open them from the dashboard: swipe left on one of their receipts and tap "Uit bon halen" (remove from this receipt), or tap "Haal ... uit alle bonnen" (remove from all receipts) at the bottom.
8. Settings (gear icon): choose the payment app (Tikkie, ING, Rabobank, ABN AMRO, bunq, KBC, Belfius or other), default tip, reminders, Face ID lock, appearance, links and "More apps by the developer".
9. Apple Watch: the watch app lists receipts with open amounts; tap one to mark people as paid (synced via iCloud). The widget "Nog te ontvangen" shows the open amount.

REGION / DATA NOTES
Tikkie and the listed banking apps are Dutch/Belgian. Splitr has no integration with them and does not log in anywhere: it only copies the amount to the clipboard and opens the app or its App Store page. The user creates the payment request in their own app and pastes the link back. Splitr is not affiliated with ABN AMRO (Tikkie) or any bank. The app works fully outside the Netherlands.

DATA SOURCES
None. All receipt text recognition runs on device with Apple's Vision framework. No network requests other than iCloud (private CloudKit database of the user).

PERMISSIONS
- Camera: only when the user taps "Bon scannen" (VisionKit document scanner).
- Photos: via the system photo picker, no library permission needed.
- Notifications: only asked when the user turns on a reminder. The app works fully when declined.
- Face ID: only when the user turns on the app lock in Settings.
- Clipboard: after "Maak Tikkie" the app only checks whether a URL is on the clipboard (detectPatterns, no prompt); the content is read only when the user taps the system Paste button.

ACCOUNT
No login required. No account exists.

IAP / ADS
The app is free and contains no in-app purchases, subscriptions or ads.

OTHER
- A review prompt (requestReview) appears at most once a week, first after 4 hours of use, never during onboarding or while locked.
- Settings contain a "More apps by the developer" card linking to the developer's website.
- Share extension: share a receipt PDF or image from Mail or Safari.
"""
notes_nl = """
WAT DE APP DOET
Splitr verdeelt een restaurantrekening aan de hand van een bon. Je scant een papieren bon (of voegt een foto of PDF van een online bon toe), tikt aan wie welke regel had, voegt fooi toe en deelt één bericht met de groep met ieders bedrag en eigen betaallink. Daarna houdt Splitr bij wie betaald heeft. De app is Nederlandstalig en gemaakt voor Nederland en België.

ZO TEST JE
1. Open de app. Een kort welkomstscherm (alleen de eerste keer) legt de app uit; tik erdoorheen en vul een naam in.
2. Tik op het dashboard op "Nieuwe bon". Kies "Bon scannen", "Uit Foto's", "Bestand of PDF" of "Handmatig invoeren".
3. Controleer de regels en tik op "Volgende". Voeg een of twee personen toe.
4. Tik bij "Wie had wat?" de initialen aan per regel. Kies een fooi en tik op "Volgende".
5. Op het deelscherm heeft iedereen "Maak Tikkie": dat opent een scherm dat het bedrag kopieert; "Open Tikkie" opent Tikkie (of de App Store-pagina). Zonder Tikkie: plak een willekeurige https-link in het linkveld en tik op "Klaar". De link komt in het groepsbericht.
6. Vink iemand af als betaald. Op het dashboard zie je "Nog te ontvangen" en "Wie moet je nog betalen"; tik op een persoon voor zijn bonnen en een herinnering.
7. Verwijderen: veeg een bon naar links op het dashboard of in "Alle bonnen" en tik op "Verwijder", of tik op "Verwijder bon" onderaan een bon. Een persoon verwijder je via het overzicht per persoon: veeg een bon naar links en tik op "Uit bon halen", of tik onderaan op "Haal ... uit alle bonnen".
8. Instellingen (tandwiel): betaalapp, standaard fooi, herinneringen, Face ID, weergave, links en "Meer apps van de ontwikkelaar".
9. Apple Watch: bonnen met open bedragen; tik erop om af te vinken (via iCloud). De widget toont het open bedrag.

REGIO
Tikkie en de genoemde bankapps zijn Nederlands/Belgisch. Splitr heeft geen koppeling en logt nergens in; het kopieert alleen het bedrag en opent de app of de App Store-pagina. Splitr is niet verbonden aan ABN AMRO (Tikkie) of een bank.

GEGEVENSBRONNEN
Geen. Tekstherkenning gebeurt op het toestel (Apple Vision). Alleen iCloud (privédatabase van de gebruiker).

TOESTEMMINGEN
Camera alleen bij "Bon scannen"; foto's via de systeemkiezer; meldingen pas bij het aanzetten van een herinnering; Face ID alleen bij vergrendelen; klembord: alleen controle óf er een link staat (zonder vraag), lezen pas bij de Plak-knop.

ACCOUNT
Geen login.

AANKOPEN / RECLAME
Gratis, geen in-app aankopen, abonnementen of reclame.

OVERIG
Review-vraag hooguit wekelijks, eerst na 4 uur gebruik; kaart "Meer apps van de ontwikkelaar"; delen-extensie voor bonnen uit Mail of Safari.
"""
r = "metadata/review_information/"
w(r + "notes.txt", notes_en)
w(r + "notes-nl.txt", notes_nl)
for f in ("first_name", "last_name", "phone_number", "email_address"):
    w(r + f + ".txt", "TODO: Léon vult in")
w(r + "demo_required.txt", "false")
w(r + "demo_user.txt", "")
w(r + "demo_password.txt", "")
