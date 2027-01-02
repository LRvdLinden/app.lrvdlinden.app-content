# App-content

Marketingmateriaal per app: App Store-pakketten en social-media-content, als zip per datum.

Indeling: `<App>/<Soort>/<JJJJ-MM-DD>/`. In elke datummap staat de zip en ernaast een map met dezelfde naam (zonder `.zip`) met de uitgepakte inhoud, zodat je de bestanden direct op GitHub kunt bekijken.

## Pasr
- `Pasr/AppStore/`: App Store-pakket (screenshots per toestel, promobeelden, teksten NL en EN, review-notities, privacy).
  2026-11-27: pakket voor 1.0.5 (build 66), verdeeld over drie zips vanwege de 100 MB-grens van GitHub: `Pasr-AppStore-2026-11-27.zip` (LEESMIJ, app-icoon, teksten NL en EN, iPhone 6,9"/6,5"/6,3"/6,1" en Apple Watch), `Pasr-AppStore-2026-11-27-iPad-en-promo.zip` (iPad 13" en promobeelden) en `Pasr-AppStore-iPhoneDuo-2026-11-27.zip` (iPhone Duo binnenscherm); samen uitgepakt in de map `Pasr-AppStore-2026-11-27/`. Screenshots alleen nl-NL (de app is alleen Nederlands), 10 per toestel. Nieuw: tickets in de stijl van Apple Wallet, Voeg toe aan Pasr en de klantenkaart van een zaak; Apple Watch Ultra 3 (422×514) in een Ultra 3-mockup met een reserve zonder kader, Series 46 mm (416×496) zonder kader, en een grote Ultra 3-mockup (1688×2056) als promobeeld. Teksten bijgewerkt: promotietekst, beschrijving, trefwoorden, nieuw in deze versie, review-notities en App Privacy. Schermen nagebouwd uit de SwiftUI-code (Playwright). Bron: `appstore/` in LRvdLinden/app.lrvdlinden.pasr (`appstore/source/`, PR #38).
  2026-11-27-2: zelfde pakket, met de knop Voeg toe aan Pasr in de scène Voeg toe aan Pasr hoger (naast de naam van de zaak, niet meer half achter het venster): iPhone 07 (6,9"/6,5"/6,3"/6,1"), iPad 10 en Duo 09 opnieuw gemaakt, en de ingevulde review-notities (testevent en klantenkaart bij de demo-zaak Apple Review). Zips `Pasr-AppStore-2026-11-27-2.zip`, `Pasr-AppStore-2026-11-27-2-iPad-en-promo.zip` en `Pasr-AppStore-iPhoneDuo-2026-11-27-2.zip`, uitgepakt in `Pasr-AppStore-2026-11-27-2/`. Bron: PR #40 in LRvdLinden/app.lrvdlinden.pasr.
- `Pasr/Socials/`: banners en postteksten voor Instagram/Facebook (post en story), met alt-teksten.
  2026-11-27: `Pasr-Socials-2026-11-27.zip` plus dezelfde bestanden uitgepakt in de map `Pasr-Socials-2026-11-27/` (alleen Nederlands, algemene promotie van app en pasr.nl): Instagram/Facebook-post 1080×1080 en 1080×1350, story/reels 1080×1920, LinkedIn-post 1200×627, Facebook-cover 1640×624 en LinkedIn-cover 1584×396, met `posts.md` (postteksten en alt-teksten). Bron: `social/pasr-2026-11-27/` in LRvdLinden/app.lrvdlinden.pasr.
  2026-11-27-2: Instagram Reel (Nederlands, algemene promotie van app en pasr.nl): `Pasr-Socials-2026-11-27-2.zip` plus dezelfde bestanden uitgepakt in de map `Pasr-Socials-2026-11-27-2/`: `reel-1080x1920.mp4` (19,0 s, 30 fps, H.264, stille audiotrack; muziek kies je zelf in Instagram), omslag `reel-cover-1080x1920.png` en `posts.md` (caption, hashtags en alt-teksten). Bron: `social/pasr-reels-2026-11-27/` in LRvdLinden/app.lrvdlinden.pasr (PR #44).
- `Pasr/OG/`: OG-afbeeldingen van pasr.nl per datum (zip én uitgepakte map), homepage en `/zakelijk/` (Nederlands). Bron: `tools/og/` in LRvdLinden/app.lrvdlinden.pasr, gepubliceerd in `website/og/`.
  2026-11-23: voorbeeld van de OG-afbeelding per stempelkaart (`/zakelijk/kaart/<kaart-id>/`, Nederlands, 1200×630). Op de site krijgt elke gepubliceerde kaart er automatisch een (`/og/zakelijk/<kaart-id>.png`). Bron: `tools/make_kaart_pages.py` in LRvdLinden/app.lrvdlinden.pasr (branch `gedeelde-pasr`).
  2026-11-27: `Pasr-OG-2026-11-27.zip` plus dezelfde bestanden uitgepakt in de map `Pasr-OG-2026-11-27/`: `home-nl.png` (pasr.nl, Pasr voor klanten) en `zakelijk-nl.png` (pasr.nl/zakelijk/ en zakelijk-subpagina's, Pasr Zakelijk), beide Nederlands, 1200×630. Bron: `tools/og/build_og_html.py` en `tools/og/render.py` in LRvdLinden/app.lrvdlinden.pasr, gepubliceerd in `website/og/`.

De bronbestanden staan in de app-repo `LRvdLinden/app.lrvdlinden.pasr` (`appstore/` en `social/`).

## Pasr Zakelijk
- `Pasr Zakelijk/Socials/`: social banners en postteksten. 2026-11-27: `PasrZakelijk-Socials-2026-11-27.zip` plus dezelfde bestanden uitgepakt in de map `PasrZakelijk-Socials-2026-11-27/` (alleen Nederlands, algemene promotie van de app en pasr.nl/zakelijk): Instagram/Facebook-post 1080×1080 en 1080×1350, story/reels 1080×1920, LinkedIn-post 1200×627, Facebook-cover 1640×624 en LinkedIn-cover 1584×396, met `posts.md` (postteksten en alt-teksten). Bron: `social/pasr-zakelijk-2026-11-27/` in LRvdLinden/app.lrvdlinden.pasr.
  2026-11-27-2: Instagram Reel (Nederlands, algemene promotie van de app en pasr.nl/zakelijk): `PasrZakelijk-Socials-2026-11-27-2.zip` plus dezelfde bestanden uitgepakt in de map `PasrZakelijk-Socials-2026-11-27-2/`: `reel-1080x1920.mp4` (19,5 s, 30 fps, H.264, stille audiotrack; muziek kies je zelf in Instagram), omslag `reel-cover-1080x1920.png` en `posts.md` (caption, hashtags en alt-teksten). Bron: `social/pasr-zakelijk-reels-2026-11-27/` in LRvdLinden/app.lrvdlinden.pasr (PR #44).
- `Pasr Zakelijk/AppStore/`: App Store-pakket voor versie 1.0.0 (build 2) van de app voor ondernemers (bundle `app.lrvdlinden.pasrzakelijk`). Screenshots in NL en EN (de app is tweetalig) voor iPhone 6,9" (1320×2868), 6,5" (1284×2778), 6,3" (1206×2622) en 6,1" (1179×2556) en iPad 13" (2064×2752), 7 per toestel en taal, de productpagina-beelden (header 5244×2950 en 3840×1646, zoekresultaten 5244×2950, 3840×2560 en 1920×1280), het app-icoon, de teksten in NL en EN in `metadata/`, de privacytekst, de review-notities (Engels met Nederlandse kopie; demo-account, contact en Apple ID nog TODO) en `app-info.md` met categorie, leeftijd, privacylabel en toegankelijkheid. Zelfde stijl als de beelden van Pasr, met het icoon van Pasr Zakelijk en het mintgroene "ZAKELIJK". De schermen zijn nagebouwd in HTML op basis van de SwiftUI-code, met voorbeelddata (Koffiebar De Hoek).
- `Pasr Zakelijk/AppStore/2026-11-27/`: beelden voor versie 1.0.4 (build 21), in twee zips vanwege de limiet van 100 MB: `PasrZakelijk-AppStore-2026-11-27-NL.zip` en `-EN-US.zip` (elk de screenshots en productpagina-beelden van die taal plus de gedeelde teksten, bron en icoon), en het complete pakket uitgepakt in `PasrZakelijk-AppStore-2026-11-27/PasrZakelijk-AppStore/`. Nieuw: 10 screenshots per iPhone/iPad-toestel (o.a. tickets aan de deur, klantenkaart met korting, gezamenlijke acties), 7 Mac-screenshots 2880×1800 in een MacBook-mockup, het icoon van build 21 en de officiële Pasr-stempel. De teksten zijn nog die van 1.0.0 (tekstupdate volgt na goedkeuring). Schermen nagebouwd uit de SwiftUI-code. Bron: `zakelijk/appstore/` in LRvdLinden/app.lrvdlinden.pasr (PR #39).

De bronbestanden staan in de app-repo `LRvdLinden/app.lrvdlinden.pasr` (branch `gedeelde-pasr`, map `zakelijk/appstore/`, bron in `zakelijk/appstore/source/`).

## A-Alerts
- `A-Alerts/AppStore/`: App Store-pakketten. 2.0.0 (2026-11-08) in één zip. 2.0.1 (build 68, 2026-11-09, met het tabblad Nieuws, AMBER Alert en Vermist Kind Alert) in twee zips vanwege de limiet van 100 MB per bestand: `-iPhone` (iPhone 6,3" en 6,1", marketingbeelden, teksten NL en EN, review-notities, privacy) en `-iPad-Mac-Watch-TV` (screenshots voor iPad, Mac, Apple Watch en Apple TV). Screenshots alleen NL. Op 2026-11-13 zijn de afbeeldingen van 2.0.1 vernieuwd met schermen uit build 84 (teksten ongewijzigd), weer in twee zips: `2026-11-13/A-Alerts-AppStore-2026-11-13-iPhone.zip` en `-iPad-Mac-Watch-TV.zip`.
- `A-Alerts/Socials/`: banners (Instagram/Facebook post 1:1 en 4:5, story/reels, Facebook- en LinkedIn-cover), OG-afbeeldingen van a-alerts.nl en postteksten met alt-teksten (NL). Per datum een map; vanaf 2026-11-10 met de iconen van AMBER Alert en Vermist Kind en posts over het tabblad Nieuws. 2026-11-11: Instagram-banners (post 1:1 en 4:5, story) over live helikopters volgen en het verkeer. 2026-11-15: complete set van vijf onderwerpen (P2000, verkeer, nieuws, helikopters, waarschuwingen), elk als Instagram/Facebook-post 1:1 en 4:5 en als story/reels, met echte schermen van de app. 2026-11-28: twee Instagram Reels (mp4, 1080×1920, 16 s, zonder geluid) over de meldingen en over helikopters en waarschuwingen, elk met een reel-cover, plus captions, hashtags en alt-teksten in `posts.md`. 2026-12-15: `2026-12-15/A-Alerts-Socials-2026-12-15.zip`: vierkante reel in de huisstijl van de hero van a-alerts.nl (mp4 1080×1080, 40 s, stille audiotrack) en dezelfde animatie als GIF 600×600, met omslag en caption/hashtags/alt-tekst in `nl/posts.md` (P2000, kaart, Lifeliner/Zulu/Chinook/PH-GOV, waarschuwingen, pushmeldingen, gratis, gemaakt door 2 Apeldoorners); bron in `bron/` (HTML-tijdlijn + render.py).

De bronbestanden staan in de app-repo `LRvdLinden/p2000-apeldoorn` (branch `a-alerts`: `AppStore/`, `social/` en `website/og/`).

## Weekdot
- `Weekdot/AppStore/`: App Store-pakket voor versie 1.0.3, in drie losse zips vanwege de limiet van 100 MB per bestand op GitHub: `-NL`, `-EN-US` en `-EN-GB`. Elke zip bevat de screenshots van die taal voor iPhone, iPad, Mac en Apple Watch, plus de teksten met Wat is nieuw. NL en EN-US bevatten ook de promobeelden, het icoon en de review-notities. EN-GB is optioneel, met dezelfde tekst en schermen als EN-US.
- `Weekdot/Socials/`: banners (Instagram/Facebook post 1:1 en 4:5, story/reels, Facebook- en LinkedIn-cover, Homey-forumbanner) met postteksten en alt-teksten (NL), plus de OG-afbeeldingen van weekdot.com (NL en EN).
- `Weekdot/OG/`: OG-afbeeldingen van weekdot.com (home, support en de nieuwe Android-pagina), in NL en EN, gedateerde zip per run (`Weekdot-OG-2026-12-07.zip`), bron `website/og/` in `LRvdLinden/weekdot`.
- `Weekdot/Homey/`: Store-assets van de Homey-app `nl.lrvdlinden.weekdot` 1.0.2: icon.svg, app-afbeeldingen small/large/xlarge, previews van de 7 widgets (licht en donker), de forumbanner en het forumtopic met de changelog.

- `Weekdot/AppStore/Weekdot-AppStore-iPhoneDuo-2026-11-20.zip`: 8 iPhone Duo-screenshots (binnenscherm 2007×2853, staand) in NL en EN, gemaakt met `appstore/tools/duo.js` op basis van de iPad-opnames (zelfde regular-indeling), voor versie 1.0.5.
- `Weekdot/AppStore/Weekdot-AppStore-2026-12-14-{NL,EN-US,EN-GB}.zip`: volledig App Store-pakket voor versie 1.1.1 (build 109), per taal vanwege de limiet van 100 MB. Zelfde screenshots als 2026-11-09 (iPhone, iPad, Mac, Apple Watch) plus de iPhone Duo-schermen (NL en EN-US), met nieuwe teksten: beschrijving (maandpaneel, dagvolgorde, Siri, Live Activity, Bedieningspaneel, Focus, menubalk, pdf, Homey), Wat is nieuw voor 1.1.1 en de notities voor App Review (EN, met NL-vertaling).

De bronbestanden staan in de app-repo `LRvdLinden/weekdot` (`appstore/`, `social/`, `website/og/` en `nl.lrvdlinden.weekdot/`).

## Simple Chess
- `Simple Chess/AppStore/`: App Store-pakket voor versie 3.0.1 (build 6), in vier losse zips per taal (`-NL`, `-EN-US`, `-DE`, `-FR`) vanwege de limiet van 100 MB per bestand op GitHub. Elke zip bevat de screenshots van die taal voor iPhone 6.3", iPhone 6.9", iPad 13" en iPad 12.9", de promobanners (5244×2950, 3840×1646, 3840×2560, 1920×1280), de teksten (naam, ondertitel, promotietekst, beschrijving, trefwoorden, Wat is nieuw), de CHANGELOG en het app-icoon.
- `Simple Chess/Socials/`: banners voor Instagram/Facebook (post 1:1 en 4:5) en story/reels in NL en EN, met postteksten en alt-teksten.

De bronbestanden staan in de app-repo `LRvdLinden/kidschess` (`AppStore/`, `social/` en `tools/`).

## VlagDagen
- `VlagDagen/AppStore/`: App Store-pakket voor versie 2.0.1. Bevat screenshots voor iPhone 6,3" (1206 × 2622) en iPad 13" (2064 × 2752), promobanners (5244 × 2950, 3840 × 1646, 3840 × 2560 en 1920 × 1280), het app-icoon, de App Store-teksten (NL) en de changelog.
- `VlagDagen/Socials/`: banners (Instagram/Facebook-post 1:1 en 4:5, story/reels, Facebook- en LinkedIn-cover) en de OG-afbeelding voor vlagdagen.nl, met postteksten en alt-teksten (NL).
- `VlagDagen/OG/`: OG-afbeeldingen van de nieuwe website vlagdagen.nl per datum (`VlagDagen-OG-<datum>.zip`). `2026-12-07`: homepage, Nederlands (`home-nl.png`, 1200 × 630), met README (pagina, taal, alt-tekst).

De bronbestanden staan in de app-repo `LRvdLinden/nl.lrvdlinden.vlagdagen` (`AppStore/`, `social/` en `website/`).

## VlagDagen BE
- `VlagDagen BE/AppStore/2026-12-07/`: App Store-pakket voor versie 2.0.0 (build 103), als zip en uitgepakt. Bevat screenshots in het Nederlands voor iPhone 6,3" (1206 × 2622) en 6,1" (1179 × 2556) en iPad 13" (2064 × 2752), 8 per toestel. Verder de header- en zoekresultaatbeelden, de teksten in het Nederlands, Frans en Engels, app-info, privacyteksten en de App Review-notities.
- `VlagDagen BE/OG/`: OG-afbeeldingen van de website vlagdagen.be per datum (`VlagDagenBE-OG-<datum>.zip`). `2026-12-07`: homepage in het Nederlands (`home-nl.png`, voor /) en het Frans (`home-fr.png`, voor /fr/), 1200 × 630, met README.

De bronbestanden staan in de app-repo `LRvdLinden/nl.lrvdlinden.vlagdagen`, map `BE/` (`BE/AppStore/` en `BE/scripts/`); de website-bronnen staan in `website/`.

## DevTools
- `DevTools/AppStore/`: App Store-pakketten per datummap (zip en uitgepakt). `2026-11-28` is versie 1.0.3: gerebrand in de platte kleuren van het nieuwe app-icoon (lichte achtergrond, icoonlagen, blauw accent, nieuw logo). Het bevat screenshots voor iPhone 6.9" en 6.3", iPad 13", Mac (2880×1800 en 1280×800) en Apple Watch (Ultra en Series), de productpagina-beelden, promobeelden, teksten in `metadata/`, review-notities, README en CHANGELOG. `2026-11-09` is versie 1.0.2 (build 23) in de oude, donkere stijl.
- `DevTools/Socials/`: banners in NL en EN voor Instagram/Facebook (post 1:1 en 4:5) en story/reels, in drie onderwerpen (overzicht, statistieken, reviews), plus de Homey-forumbanner. Per taal een `posts.md` met postteksten en alt-teksten.
- `DevTools/Homey/`: Store-assets van de Homey-app `nl.lrvdlinden.appstoreconnect` (App Store Connect) 1.1.1: icon.svg, app-afbeeldingen small/large/xlarge, de iconen en afbeeldingen van beide drivers (App Store-app en Alle apps), previews van de 3 widgets (licht en donker), de forumbanner en het forumtopic met de changelog.

De bronbestanden staan in de app-repo `LRvdLinden/DevTools` (`AppStore/` en `nl.lrvdlinden.appstoreconnect/`).

## Tunr
- `Tunr/AppStore/`: App Store-pakket voor versie 1.0.0 (build 51): Engelse screenshots uit de echte app voor iPhone 6,9" en 6,3", iPad 13", Mac en Apple TV, de Apple TV-merkbeelden (Top Shelf, app-iconen), promobeelden (header en zoekresultaten), het app-icoon en de App Store-teksten in NL en EN. Nog zonder Apple Watch-screenshots.
- `Tunr/Socials/`: banners in NL en EN (Instagram/Facebook-post 1:1 en 4:5, story/reels, Facebook- en LinkedIn-cover) met postteksten en alt-teksten, plus de OG-afbeelding van tunr.online.

De bronbestanden staan in `LRvdLinden/int-radio-app` (`social/` en `tools/make_social.py`) en `LRvdLinden/tunr-beheer` (`appstore/tunr/en`).

## HealthSync (nu HealthLink)
De iPhone-app heet sinds versie 1.0.3 **HealthLink** (voorheen HealthSync); de map heet nog `HealthSync`.
- `HealthSync/AppStore/2026-12-08/`: App Store-pakket 1.0.3 (build 17) van HealthLink, in twee zips per taal (`-NL` en `-EN`): screenshots voor alle iPhone-formaten (6.9", 6.5", 6.3", 6.1" en 5.5") met de nieuwe naam, de productpagina-headers (met iPhones en als artwork, 5244×2950 en 3840×1646), de App Store-teksten met naam "HealthLink for Homey" en Wat is nieuw voor 1.0.3, het privacybeleid, de App Store Connect-instellingen met review-notities en het app-icoon.
- `HealthSync/AppStore/2026-11-09/`: vorig pakket (HealthSync 1.0.1).
- `HealthSync/Socials/2026-11-09/`: banners voor HealthSync en Apple Health voor Homey samen (Instagram/Facebook post 1:1 en 4:5, story/reels, Facebook- en LinkedIn-cover, Homey-forumbanner) in NL en EN, met postteksten en alt-teksten. Deze tonen nog de oude naam HealthSync.
- `HealthSync/Homey/2026-12-08/`: Store-assets van de Homey-app `nl.lrvdlinden.applehealth` 1.0.5: app-icoon en afbeeldingen small/large/xlarge, het driver-icoon en de driverafbeeldingen, previews van de 14 widgets (licht en donker), de capability-iconen, en de forumteksten (changelog-topic 1.0.5 en het bijgewerkte starttopic).
- `HealthSync/Homey/2026-11-09/`: vorige Homey-assets (1.0.3).
- `HealthSync/OG/`: og-afbeeldingen van de website healthlink.lrvdlinden.app (homepage en privacy, NL en EN, 1200×630). Bron: `tools/og.py` in `LRvdLinden/Apple-HealthSync-ios`, uitvoer in `website/og/`.

De bronbestanden staan in de app-repo's `LRvdLinden/Apple-HealthSync-ios` (`appstore/`) en `LRvdLinden/Apple-HealthSync-Homey` (`assets/`, `drivers/`, `widgets/`).

## Liftr
- `Liftr/AppStore/`: App Store-pakket voor versie 1.0.0, in NL en EN. Bevat screenshots voor iPhone 6,3" en 6,1", iPad 13" en Apple Watch (6 maten), promobeelden (header 5244×2950 en 3840×1646, zoekresultaten 5244×2950, 3840×2560 en 1920×1280), de teksten in `metadata/` (naam, ondertitel, promotietekst, beschrijving, trefwoorden, Wat is nieuw, URL's), de review-notities, de privacyverklaring en `app-info.md` met categorie, leeftijd, privacylabel, toegankelijkheid en de medische-hulpmiddelverklaring.
- `Liftr/AppStore/Liftr-AppStore-iPhoneDuo-2026-11-22.zip`: aanvulling met iPhone Duo-screenshots in NL en EN: buitenscherm 1398×2034 (7 per taal) en binnenscherm 2007×2853 (5 per taal).
- `Liftr/Socials/`: banners in NL en EN voor Instagram/Facebook (post 1:1 en 4:5), story/reels en de Facebook- en LinkedIn-cover, met per taal een `posts.md` met postteksten en alt-teksten. De link op de banners is liftr.nu.

De bronbestanden staan in de app-repo `LRvdLinden/nl.lrvdlinden.liftr` (`AppStore/`, `social/`, `tools/appstore/` en `tools/social/`).
## Bingr
- `Bingr/AppStore/`: App Store-pakket voor versie 1.0.5, in twee losse zips per taal (`-NL` en `-EN-US`) vanwege de limiet van 100 MB per bestand op GitHub. Elke zip bevat de screenshots van die taal voor iPhone 6,3" en 6,1", iPad 13", Apple TV en Mac, de promobeelden, de teksten (met de definitieve Wat is nieuw van 1.0.5), app-info, privacy en de review-notities (zonder wachtwoord van het demo-account).
  2026-11-30: nieuwe set iPhone Duo-screenshots (binnenscherm 2007×2853, 4 per taal, `iphone-duo-inner/`) in `Bingr/AppStore/2026-11-30/` (zelfde indeling, `-NL` en `-EN-US`); upload in App Store Connect kan nog niet (Apple: later dit jaar). Bron in de app-repo (`AppStore/`, branch main).
  2026-12-04: en-US-pakket voor versie 1.1.7 (build 221) in `Bingr/AppStore/2026-12-04/Bingr-AppStore-EN-US-2026-12-04.zip` (80 MB, alleen en-US; nl-NL blijft op 1.0.5): alle screenshots (iPhone, iPad, Apple TV, Mac, Duo) en de header- en zoekresultaatbeelden opnieuw met echte covers van de populairste films en series (TMDB), zonder verzonnen omschrijvingen bij die titels; nieuwe teksten (promotietekst, release notes, beschrijving met proef, Premium en Lifetime en abonnementsinformatie, review-notities met CarPlay en betaalopties) en `app-info.md` in het Engels. Bron: branch `appstore-echte-covers` in LRvdLinden/iptv-ios-appletv (`AppStore/generator/`).
- `Bingr/OG/`: og:image per changelog-versie voor https://bingr.online/changelog/<versie>/ (1200×630, NL en EN, alle 16 versies 1.0.0 t/m 1.1.6, met alt-teksten en de apparaat-iconen van die versie), zip `Bingr-OG-2026-12-02.zip`. Bron: LRvdLinden/bingr-website, map `assets/og/changelog/` en `assets/og/en/changelog/` (generator `tools/make_changelog_pages.py`).
- `Bingr/Ads/`: advertentie-GIFs (Engels, lus van 12 s, met het Bingr-woordmerk en schuin schuivende posters). 2026-12-11: `Bingr-Ads-2026-12-11.zip` plus dezelfde bestanden uitgepakt in de map `Bingr-Ads-2026-12-11/`: `bingr-ad-1200x300.gif` en `bingr-ad-1200x200.gif`, met `README.md`.
- `Bingr/Socials/`: banners voor algemene promotie (Instagram/Facebook post 1:1 en 4:5, story/reels, Facebook- en LinkedIn-cover) in NL en EN, met postteksten en alt-teksten.
  2026-11-29: Instagram Reel in het Engels (`Bingr-Reel-2026-11-29`: geanimeerde mp4 1080×1920 van 30 s met zelfgemaakte beat, reel-cover 9:16 en 4:5, `reel-posts.md` met caption, hashtags, alt-tekst en shotlist, en de bron in `bron/`), over versie 1.1.3 (Catch-up, nieuwe afleveringen, alle servers in één lijst, Premium).
  2026-12-29: Instagram Reel in het Engels (`Bingr-Reel-2026-12-29`: mp4 1080×1920 van 30 s met zelfgemaakte beat, echte covers en echte app-schermen, omslag 9:16, `reel-posts.md` met caption, alt-tekst en shotlist, bron in `bron/`), plus dezelfde map als zip.

De bronbestanden staan in de app-repo `LRvdLinden/iptv-ios-appletv` (`AppStore/` en `social/`).

## Jigglr
- `Jigglr/OG/`: OG-afbeeldingen van de website jigglr.lrvdlinden.app per datum (`Jigglr-OG-<datum>.zip`). `2026-12-07`: homepage in het Nederlands (`home-nl.png`, voor / en de NL-subpagina's) en het Engels (`home-en.png`, voor /en/), 1200 × 630, met README (pagina, taal, alt-tekst). Bron: de website van Jigglr (map `og/` in de website-ZIP; de site staat niet in een repo).
- `Jigglr/AppStore/2026-12-07/`: Mac App Store-pakket voor 1.0.0 (1), `Jigglr-AppStore-2026-12-07.zip` plus uitgepakt in `Jigglr-AppStore-2026-12-07/`: 6 Mac-screenshots 2880×1800 per taal (nl-NL en en-US, de app is tweetalig) in een MacBook-mockup, header- en zoekresultaatbeelden (5244×2950, 3840×1646, 3840×2560, 1920×1280), teksten NL en EN in `metadata/` (naam Jigglr: Mouse Mover), privacytekst, review-notities (Engels met Nederlandse kopie; Apple ID en telefoon nog TODO) en `app-info.md`. Schermen nagebouwd uit de SwiftUI-code (Playwright). Bron: `AppStore/` in LRvdLinden/jigglr.lrvdlinden.app.
- `Jigglr/MicrosoftStore/2026-12-07/`: Microsoft Store-pakket voor Jigglr: Mouse Mover (Store ID 9N398BQ3X4MV, uitgever Appster.nu), `Jigglr-MicrosoftStore-2026-12-07.zip` plus uitgepakt: listingteksten NL en EN, aanvullende velden en bijschriften, 5 screenshots 3840×2160 per taal, box art 1:1, Store-logo 300×300, poster art 2:3 (per taal) en super hero art 16:9. Schermen nagebouwd uit de WinForms-code. Bron: `MicrosoftStore/` in LRvdLinden/jigglr.lrvdlinden.app.
  2026-12-07-2: zelfde pakket plus `store-metadata.md` met alle Partner Center-velden veld voor veld in NL en EN (prijs en beschikbaarheid, eigenschappen, productverklaringen, systeemvereisten, IARC-antwoorden, pakketten, certificeringsnotities, vermelding per taal) en losse tekstbestanden per veld in `metadata/`. `Jigglr-MicrosoftStore-2026-12-07-2.zip`, uitgepakt in `Jigglr-MicrosoftStore-2026-12-07-2/`.

## PixelForges
- `PixelForges/OG/`: OG-afbeelding van pixelforges.nl (NL, 1200×630), gebruikt op de homepage en de privacypagina, met een README per afbeelding (pagina, taal, formaat, alt-tekst).
- `PixelForges/Socials/`: banners in de PixelForges-huisstijl (NL): Instagram/Facebook-post 1:1, portfolio- en prijzen-post 4:5, story/reels, Facebook-omslag, LinkedIn-bedrijfsbanner en persoonlijke achtergrond, X-header, profielfoto's, webbanners (728×90, 970×250, 300×250, 160×600), presentatiedia 1920×1080, e-mailhandtekening en logo's, met `posts.md` met postteksten en alt-teksten. De kleinere formaten ook in `2x/`.
- `PixelForges/Socials/2026-12-08/`: YouTube-set (NL): kanaalbanner 2560×1440 (veilige zone 1546×423), profielfoto 800×800, transparant video-watermerk 150×150 en een thumbnail-sjabloon 1280×720 (voorbeeld en lege achtergrond), met `posts.md` met kanaalbeschrijving, alt-teksten en uploadtips.
- `PixelForges/Socials/2026-12-29/`: Instagram-reel "Wij bouwen" (NL, 1080×1920, 14 s) met bronbestanden en `posts.md` met postteksten en alt-tekst; `-2.zip` is de versie waarin de bal heen en weer rolt, `-3.zip` voegt de reel-cover (1080×1920 en 1080×1350) toe.

De bronbestanden staan in de site-repo `LRvdLinden/pixelforges` (`brand/templates/`, `brand/render.py`, `brand/render_youtube.py`, `social/` en `site/og.png`).

## lrvdlinden.app
- `lrvdlinden.app/OG:image/`: de OG-afbeeldingen van lrvdlinden.app per datum: NL (live op de site), EN en de vierkante versie (1080×1080).
- `lrvdlinden.app/Socials/`: banners voor algemene promotie in NL en EN (Instagram/Facebook post 1:1 en 4:5, story/reels, LinkedIn-post, X/Bluesky/Threads, Facebook- en LinkedIn-cover), met per taal een `posts.md` met postteksten en alt-teksten.

De bronbestanden staan in de site-repo `LRvdLinden/app.lrvdlinden` (`social/`, `tools/social/` en `site/og-image*.jpg`).

## Bekendr
- `Bekendr/AppStore/`: App Store-pakket voor versie 1.0.0 (build 1). Bevat screenshots (alleen NL, de app is alleen Nederlandstalig) voor iPhone 6,3" (1206×2622) en 6,1" (1179×2556), iPad 13" (2064×2752) en 12,9" (2048×2732) en Mac (2880×1800, 2560×1600, 1440×900, 1280×800), de productpagina-beelden (header 5244×2950 en 3840×1646, zoekresultaten 5244×2950, 3840×2560 en 1920×1280), de teksten in NL en EN in `metadata/` (naam, ondertitel, promotietekst, beschrijving, trefwoorden, Wat is nieuw, URL's), de privacyverklaring, de review-notities en `app-info.md` met categorie, leeftijd, privacylabel en toegankelijkheid. De zip met `-2` is bijgewerkt met Vandaag, routes, feedback en het nieuwe privacylabel (feedback, apparaatnummer als hash en grove locatie voor het weer).
- `Bekendr/Socials/`: banners (NL, algemene promotie van app en website) voor Instagram/Facebook (post 1:1 en 4:5), story/reels, LinkedIn-post, X/Bluesky/Threads, Facebook-cover en LinkedIn-cover, met `posts.md` met postteksten en alt-teksten. De zip met `-2` is de bijgewerkte set met "Download in de App Store en Google Play". `Bekendr-Socials-2026-11-12.zip`: twee Instagram-posts (1080×1080 en 1080×1350, NL, algemene promotie, link naar de website) met posttekst en alt-teksten.
- `Bekendr/OG/`: OG-afbeelding van bekendr.lrvdlinden.app (NL, 1200×630) voor de homepage, privacy en support.

De bronbestanden staan in de app-repo `LRvdLinden/app.lrvdlinden.bekendr` (`AppStore/`, `social/` en `website/og/`).

## René Smaal Karate
- `René Smaal Karate/Socials/`: banners voor algemene promotie van renesmaal.nl (Stichting RSK Apeldoorn) in het Nederlands: Instagram/Facebook-post 1:1 en 4:5, story/reels, LinkedIn-post en de Facebook- en LinkedIn-cover, in de huisstijl van de site (navy, Barlow/Barlow Condensed, clublogo). Met `posts.md` met postteksten en alt-teksten. De links op de banners zijn renesmaal.nl en renesmaal.nl/proefles.

Er is geen repo voor deze website; de bronbestanden (`bron/build.py` en het logo) zitten in de zip zelf.

## Bert van de Wiel
- `Bert van de Wiel/OG/`: og:image (1200 × 630, NL) voor de persoonlijke startpagina bertvandewiel.nl: home.

Er is geen repo voor deze website; het sjabloon (`bron/og.html`) en het renderscript zitten in de zip zelf.

## Noodpakket
- `Noodpakket/AppStore/`: App Store-pakket voor versie 1.0.0. Bevat screenshots voor iPhone 6,3" (1206 × 2622), iPhone 6,1" (1179 × 2556) en iPad 13" (2064 × 2752), promobanners (5244 × 2950, 3840 × 1646, 3840 × 2560 en 1920 × 1280), de App Store-teksten, privacyteksten, app-info en App Review-notities, in het Nederlands en Engels.
- `Noodpakket/OG/`: og:images (1200 × 630, NL) voor noodpakket.lrvdlinden.app: home, support en privacy.
- `Noodpakket/Socials/`: banners voor algemene promotie van app en website (Instagram/Facebook-post 1:1 en 4:5, story/reels, LinkedIn-post, X/Bluesky/Threads, Facebook- en LinkedIn-cover, Homey-forumbanner en OG), met postteksten en alt-teksten (NL).

Sinds `2026-11-11-2` gebruikt Noodpakket de nieuwe huisstijl (paars en geel, met een 72-uursring als icoon en een afbeelding bij elk onderdeel van het pakket). De sets van `2026-11-11` zijn nog in de oude groene stijl en blijven als historie bewaard.

De bronbestanden staan in de app-repo `LRvdLinden/app.lrvdlinden.noodkoffer` (`AppStore/`, `social/`, `web/og/` en `design/appstore-src/`).

## Pairr
- `Pairr/Socials/`: banners voor algemene promotie van app en website in NL en EN (aparte sets): Instagram/Facebook-post 1:1 en 4:5, story/reels en de Facebook- en LinkedIn-cover, met per taal `posts.md` met posttekst en alt-teksten. CTA: "Binnenkort in de App Store" en pairr.lrvdlinden.app.
- `Pairr/AppStore/`: App Store-pakket voor versie 1.0.0 (build 7). Screenshots in NL en EN (de app is meertalig) voor iPhone 6,3" (1206×2622) en 6,1" (1179×2556), iPad 13" (2064×2752) en 12,9" (2048×2732), Mac (2880×1800, 2560×1600, 1440×900, 1280×800) en Apple Watch (416×496 en 422×514), de productpagina-beelden (header 5244×2950 en 3840×1646, zoekresultaten 5244×2950, 3840×2560 en 1920×1280), de teksten in NL en EN in `metadata/`, de privacyverklaring, de review-notities en `app-info.md` met categorie, leeftijd, privacylabel en toegankelijkheid. De schermen zijn nagemaakt in HTML op basis van de SwiftUI-code.
- `Pairr/OG/`: og:image van pairr.lrvdlinden.app (1200 × 630, Engelse tekst), gebruikt op alle pagina's in NL en EN (home, privacy, support). De set `2026-11-12-2` noemt de prijs (eenmalige aankoop van € 0,99) in plaats van gratis.

De bronbestanden staan in de app-repo `LRvdLinden/app.lrvdlinden.pairr` (`AppStore/`, `tools/appstore/`, `tools/web/`, `web/og/`, `tools/social/` en `social/`).

## Kentr
- `Kentr/AppStore/`: App Store-pakket voor versie 1.0.0 (build 1). Bevat screenshots (alleen NL, de app is alleen Nederlandstalig) voor iPhone 6,3" (1206×2622) en 6,1" (1179×2556) en iPad 13" (2064×2752) en 12,9" (2048×2732), 7 per toestel, de productpagina-beelden (header 5244×2950 en 3840×1646, zoekresultaten 5244×2950, 3840×2560 en 1920×1280), de teksten in NL en EN in `metadata/` (naam, ondertitel, promotietekst, beschrijving, trefwoorden, Wat is nieuw, URL's), de privacyverklaring, de review-notities en `app-info.md` met categorie, leeftijd, privacylabel ("Data Not Collected") en toegankelijkheid. De schermen zijn nagemaakt in HTML op basis van de SwiftUI-code, met fictieve kentekens; de bronbestanden (`bron/`) zitten in de zip.
- `Kentr/Socials/`: banners voor de lancering van de app (NL, de app is alleen Nederlandstalig): Instagram/Facebook-post 1:1 en 4:5, story/reels, LinkedIn-post, X/Bluesky/Threads, Facebook-cover en LinkedIn-cover, met `posts.md` met postteksten en alt-teksten. CTA: "Binnenkort in de App Store" en kent.lrvdlinden.app. De schermen zijn nagebouwd in HTML op basis van de SwiftUI-code; alle kentekens zijn fictief.

De bronbestanden van de socials (`bron/build.py`, de HTML per banner en het icoon) zitten in de zip zelf; de app staat in `LRvdLinden/app.lrvdlinden.Kentr`.

## 112Heli
- `112Heli/OG/`: og:images van 112heli.lrvdlinden.app (1200 × 630, alleen NL): home (ook voor privacy, support en 404), live kaart en toestellen (ook voor een los toestel), met een `README.md` met alt-teksten. De set `2026-11-14-2` gebruikt de EC135 als standaard-Zulu in plaats van de AW139. De set `2026-11-15` heeft de nieuwe huisstijl: blauwe achtergrond met witte radar, rode markering en het nieuwe app-icoon. De set `2026-12-05` heeft de nieuwe eigen tekeningen van de Lifeliner en de politiehelikopter. De set `2026-12-05-2` heeft op de home-afbeelding "In de App Store" in plaats van "Gratis app" (112Heli is betaald).

- `112Heli/AppStore/`: App Store-pakket voor versie 1.0.0 (build 7). Screenshots alleen in NL (de app is alleen Nederlandstalig) voor iPhone 6,3" (1206×2622) en 6,1" (1179×2556), iPad 13" (2064×2752) en 12,9" (2048×2732), Mac (2880×1800, 2560×1600, 1440×900, 1280×800) en Apple TV (3840×2160 en 1920×1080), de productpagina-beelden (header 5244×2950 en 3840×1646, zoekresultaten 5244×2950, 3840×2560 en 1920×1280), de teksten in NL en EN in `metadata/`, de privacyverklaring (ook voor Apple TV), de review-notities en `app-info.md` met categorie, leeftijd, privacylabel en toegankelijkheid. De schermen zijn nagebouwd in HTML op basis van de SwiftUI-code; bronnen in `tools/appstore/` van de app-repo. Vanaf `2026-11-15` in de nieuwe huisstijl (blauw met het nieuwe app-icoon); de Apple TV-screenshots zijn ongewijzigd. De set `2026-11-28` (build 14) heeft 8 Mac- en 8 Apple TV-screenshots (toestellen, toesteldetail, historie, vlucht terugkijken, instellingen, Max; op Apple TV ook route, weer, info) en nieuwe store-teksten in NL en EN; iPhone, iPad en productpagina-beelden zijn gelijk aan `2026-11-15`. De set `2026-12-05` (1.0.2, build 19) heeft in alle screenshots en productpagina-beelden de nieuwe eigen tekeningen van de Lifeliner, de politie-EC135 en de politie-AW139; teksten zijn gelijk aan `2026-11-28`. De set `2026-12-05-2` is gelijk, maar `app-info.md` en de review-notities noemen de app nu betaald in plaats van gratis.
- `112Heli/Socials/`: banners voor algemene promotie van app en website (alleen NL): Instagram/Facebook-post 1:1 en 4:5, story/reels en LinkedIn-post, met `posts.md` met postteksten en alt-teksten. CTA: "Binnenkort in de App Store" en 112heli.lrvdlinden.app. De set `2026-11-15` is in de nieuwe blauwe huisstijl en heeft ook een Facebook-omslag (1640×624) en LinkedIn-omslag (1584×396). De set `2026-11-28` is een Instagram-reel (1080×1920, 18,6 s, zonder geluid) met cover en `posts.md` met posttekst en alt-teksten (alleen NL); bron in `social/reel/` van de app-repo. Gebruik `2026-11-28-3`: met "Download in de App Store" (112Heli staat live) en vliegende helikopters (Lifeliner, Zulu, Apache, Chinook); `2026-11-28` noemt nog "Binnenkort", `2026-11-28-2` heeft nog stilstaande helikopters. De set `2026-12-05` is de actuele: alle banners, de reel en de cover met de nieuwe eigen tekeningen van de Lifeliner en de politiehelikopter, en overal "Download in de App Store"; gebruik `2026-12-05-2`, waarin de postteksten niet meer "gratis" zeggen (112Heli is betaald).

De bronbestanden staan in de app-repo `LRvdLinden/app.lrvdlinden.112heli` (`website/og/`, `social/src/` en `social/`).

## MV3
- `MV3/OG/`: og:image van mv3jet.nl (de set `2026-11-15` nog met het oude adres mv3.lrvdlinden.app) (1200 × 630, alleen NL) voor de homepage, met een `README.md` met de alt-tekst. Website door PixelForges.
- `MV3/Socials/`: banners voor algemene promotie van de website (alleen NL): Instagram/Facebook-post 1:1 en 4:5 en story/reels, met `posts.md` met postteksten en alt-teksten. CTA: mv3jet.nl (vanaf de set `2026-11-15-2`; de eerste set noemt nog mv3.lrvdlinden.app).

De bronbestanden staan in de repo `LRvdLinden/app.lrvdlinden.112heli`, map `mv3/` (`mv3/tools/` voor de og-afbeelding, `mv3/social/` voor de banners).

## BingrTrack
- `BingrTrack/AppStore/`: App Store-pakket voor versie 1.0.0 (build 13): metadata in NL en EN, privacy, review-notities (zonder demo-account), app-info en 36 afbeeldingen (nl-NL en en-US; iPhone 6,3" en 6,1" en iPad 13", 6 per apparaat en taal). `BingrTrack-AppStore-2026-11-30-2.zip` (23 MB) is de definitieve versie: afbeeldingen in de opmaak van de Bingr-pakketten, met de rechtenvrije demo-covers van Bingr (nl voor nl-NL, en voor en-US). `BingrTrack-AppStore-2026-11-30.zip` is de eerdere versie met zelfgetekende kaarten. Het zijn getrouwe nabouw-schermen, geen simulatoropnames. 2026-12-04: `BingrTrack-AppStore-2026-12-04.zip` voor build 17, alleen en-US: nieuwe beschrijving, release notes en review-notities, en screenshots 02-06 met echte TMDB-covers (de nl-NL-set blijft die van build 13). `BingrTrack-AppStore-2026-12-04-2.zip` is de bijgewerkte versie: ook het welkomscherm (01) met echte TMDB-covers en een label "Example" bij de voorbeeldcijfers in screenshot 06 (de eerste zip van die dag blijft staan). `BingrTrack-AppStore-2026-12-04-3.zip` voegt de map `AppStore/marketing/en-US/` toe met vijf promobanners (header 5244x2950 en 3840x1646; zoekresultaten 5244x2950, 3840x2560 en 1920x1280) met echte TMDB-covers. Bron: LRvdLinden/bingr-track, branch `appstore/build-17`.
- `BingrTrack/OG/`: og:image voor https://track.bingr.online (1200×630) in NL en EN, met alt-teksten (2026-11-30; nieuwe set met Bingr | Track-logo in `BingrTrack-OG-2026-12-04.zip`). Bron: LRvdLinden/bingr-track, map `web/og/`.
Bronbestanden van het App Store-pakket: app-repo `LRvdLinden/bingr-track` (`AppStore/`, branch `appstore/build-13`, generator in `AppStore/generator/`).

## Splitr
- `Splitr/AppStore/`: App Store-pakket voor versie 1.0.0 (build 4), alleen NL (op verzoek; de app zelf is NL/EN/FR). `Splitr-AppStore-2026-12-05.zip` bevat screenshots voor iPhone 6,3" (1206×2622) en 6,1" (1179×2556) en iPad 13" (2064×2752) en 12,9" (2048×2732), 7 per toestel (dashboard, bon scannen, wie had wat, Tikkie per persoon, per persoon, betaalapp, verwijderen), Apple Watch (2 schermen in 422×514, 416×496 en 410×502), de productpagina-beelden (header 5244×2950 en 3840×1646, zoekresultaten 5244×2950, 3840×2560 en 1920×1280), de teksten in NL in `metadata/` (naam, ondertitel, promotietekst, beschrijving, trefwoorden, Wat is nieuw, URL's), de privacyverklaring, de review-notities (Engels met NL-kopie) en `app-info.md` met categorie (Finance, Food & Drink), leeftijd, privacylabel ("Data Not Collected") en toegankelijkheid. De schermen zijn nagebouwd in HTML op basis van de SwiftUI-code, met fictieve namen en bedragen; de generator zit in `bron/` in de zip.

- `Splitr/AppStore/2026-12-05/Splitr-AppStore-2026-12-05-2.zip`: bijgewerkt volledig pakket (build 5): 8 screenshots per iPhone- en iPad-maat, met nr. 08 "Ook op je Apple Watch" (iPhone naast een Apple Watch Ultra 3), en 5 Apple Watch-schermen zonder rand in 422×514, 416×496 en 410×502 (nog te ontvangen, bon openen, afvinken, alles betaald, lege staat). Overige bestanden ongewijzigd.

- `Splitr/Socials/Splitr-Socials-2026-12-05.zip`: feestdagen-campagne in het Nederlands: Instagram/Facebook 1080×1080 en 1080×1350, Story/Reels 1080×1920 en LinkedIn 1200×627 met de kop "Feestdagen eerlijk gedeeld" en "Download in de App Store", plus `posts.md` met postteksten en alt-teksten en de generator in `bron/`.
- `Splitr/Socials/Splitr-Socials-2026-12-06.zip`: Instagram Reel (Nederlands, feestdagen): `reel-1080x1920.mp4` (19,5 s, 30 fps, H.264, stille audiotrack; muziek kies je zelf in Instagram), omslag `reel-cover-1080x1920.png` en `posts.md` (caption, hashtags en alt-teksten), in de stijl van de Pasr-reel. Bron: `social/splitr-reels-2026-12-06/` in de app-repo.

Bronbestanden: app-repo `LRvdLinden/app.lrvdlinden.Splitr`, mappen `AppStore/` en `social/`.

## Cable Maps
- `Cable Maps/AppStore/`: App Store-pakket voor versie 2.0.1 (build 202), als zip en uitgepakt ernaast. Screenshot-banners in en-US voor iPhone 6.3" (1206×2622, 1179×2556) en iPad 13" (2064×2752, 2048×2732), teksten in nl-NL en en-US (naam, ondertitel, promotietekst, beschrijving, trefwoorden, Wat is nieuw, URL's), privacyteksten, App Review-notities, app-info en het nieuwe app-icoon.

Het Xcode-project is in de chat als zip geleverd; er is (nog) geen app-repo.

## Overstapr
- `Overstapr/OG/`: og:image van overstapr.lrvdlinden.app (1200 × 630, alleen NL), gebruikt op home, privacy, support en 404, met een `README.md` met de alt-tekst.

De bronbestanden staan in de app-repo `LRvdLinden/app.lrvdlinden.Overstapr` (map `website/`, og-bron `website/og/home.png`).

## ShotKit
- `ShotKit/AppStore/2026-12-07/`: Mac App Store-pakket voor 1.0.0 (1), `ShotKit-AppStore-2026-12-07.zip` plus uitgepakt in `ShotKit-AppStore-2026-12-07/`: 6 Mac-screenshots 2880×1800 per taal (nl-NL en en-US; de app ondersteunt 10 talen) in een MacBook-mockup, header- en zoekresultaatbeelden (5244×2950, 3840×1646, 3840×2560, 1920×1280), teksten NL en EN in `metadata/` (naam ShotKit: Screenshot & Markup), privacytekst, review-notities (Engels met Nederlandse kopie; Apple ID en telefoon nog TODO) en `app-info.md`. Schermen nagebouwd uit de SwiftUI-code (Playwright). Bron: `AppStore/` en `tools/appstore/render.py` in LRvdLinden/app.lrvdlinden.shotKit.

## Docr
- `Docr/AppStore/2026-12-09/`: App Store-pakket voor 1.0.0 (build 2), `Docr-AppStore-2026-12-09.zip` plus uitgepakt in `Docr-AppStore-2026-12-09/`: screenshots in nl-NL en en-US voor iPhone 6.3" (1206×2622) en 6.1" (1179×2556), 6 per taal, en iPad 13" (2064×2752) en 12.9" (2048×2732), 4 per taal, met kop en toestel op blauw; header- en zoekresultaatbeelden per taal; teksten NL en EN (naam Docr: Scanner & PDF), privacytekst, review-notities (Engels met Nederlandse kopie; telefoon en e-mail TODO) en `app-info.md`. Schermen nagebouwd uit de SwiftUI-code (Playwright). Bron: `AppStore/` en `tools/appstore/docr_shots.py` in LRvdLinden/app.lrvdlinden.docr.
- `Docr/OG/`: og:images van de website docr.lrvdlinden.app per datum (`Docr-OG-<datum>.zip`, zip én uitgepakte map). `2026-12-09`: home, support en privacy, 1200 × 630, in het Nederlands (voor `/`, `/support/`, `/privacy/`) en het Engels (voor de Engelse versie onder `/en/`), met README (pagina, taal, alt-tekst). Bron: map `og/` in de website-ZIP van Docr (de site staat niet in een repo; de app staat in `LRvdLinden/app.lrvdlinden.docr`).

## BackupTools
- `BackupTools/OG/`: OG-afbeeldingen van backuptools.lrvdlinden.app per datum (`BackupTools-OG-<datum>.zip`). `2026-12-19`: homepage in het Engels (`home-en.jpg`, og:image voor / en /privacy/) en het Nederlands (`home-nl.jpg`, voor Nederlandse socials), 1200 × 630, met README (pagina, taal, alt-tekst). Bron: `website/_src/og/` in LRvdLinden/app.lrvdlinden.backuptools, gepubliceerd in `website/og/`. `2026-12-29`: Android-pagina /android/ in het Engels (`android-en.jpg`, og:image) en het Nederlands (`android-nl.jpg`), 1200 × 630, met README.
  De set `2026-12-19-2` is in lichte modus (huisstijl van het handboek).
  De set `2026-12-19-3` toont het nieuwe Overzicht-dashboard (0.2.1).
- `BackupTools/AppStore/`: App Store-pakket van de Apple-app 1.0.0 (build 1), `BackupTools-AppStore-2026-12-20.zip`: screenshots in nl-NL en en-US voor iPhone 6,3" (1206×2622) en 6,1" (1179×2556) (6 stuks), iPad 13" (2064×2752) en 12,9" (2048×2732) (4), Mac (2880×1800 en 2560×1600, 3) en Apple Watch (422×514 en 416×496, 3, zonder kader); marketingbeelden (Header 5244×2950 en 3840×1646, Search Results 5244×2950, 3840×2560 en 1920×1280); teksten nl-NL en en-US (fastlane-mappen), privacyverklaring NL/EN, App Review-notities (EN, met NL-referentie, demovideo nog toe te voegen), app-info met App Privacy (Data Not Collected) en toegankelijkheid. Screenshots nagebouwd uit de SwiftUI-code, met de echte webinterface en demodata (Playwright). Bron: `companion/apple/AppStore/` en `companion/apple/tools/appstore/` in LRvdLinden/app.lrvdlinden.backuptools.

## Standr
- `Standr/AppStore/`: App Store-pakket 1.0.0 (build 1), `Standr-AppStore-2026-12-11.zip`: screenshots alleen nl-NL (de app is alleen Nederlands), 6 per toestel voor iPhone 6,3" (1206×2622), 6,1" (1179×2556) en iPad 13" (2064×2752), plus 2 Apple Watch-schermen (422×514 en 416×496, zonder kader); teksten nl-NL en en-US (fastlane-mappen), privacyverklaring NL/EN, App Review-notities (EN, met NL-referentie), app-info met App Privacy (Data Not Collected) en toegankelijkheid. Screenshots nagebouwd uit de SwiftUI-code (Playwright). Bron: `AppStore/` in LRvdLinden/app.lrvdlinden.standr.
  2026-12-12: `Standr-AppStore-2026-12-12.zip`: nieuwe iPhone- en iPad-screenshots met de echte iOS 26-tabbalk en schermopbouw (Overzicht, Insights, Invullen, voorschot, jaarafrekening per maand, tarieven 2026/2027); Watch, teksten, privacy en review-notities ongewijzigd.
  2026-12-12 (2): `Standr-AppStore-2026-12-12-2.zip`: dezelfde inhoud plus marketingbeelden (Header 5244×2950 en 3840×1646, Search Results 5244×2950, 3840×2560 en 1920×1280) en app-previews (iPhone 886×1920 en iPad 1200×1600, 21,5 s, met posterframe).
- `Standr/Socials/`: banners en postteksten voor Instagram/Facebook (post en story), met alt-teksten.
  2026-12-11: `Standr-Socials-2026-12-11.zip` plus dezelfde bestanden uitgepakt in de map `Standr-Socials-2026-12-11/` (alleen Nederlands, algemene promotie van de app en standr.lrvdlinden.app): Instagram/Facebook-post 1080×1080 en 1080×1350 en story/reels 1080×1920, met `posts.md` (postteksten en alt-teksten) en de HTML-bronnen in `nl/bron/`. Bron: `social/standr-2026-12-11/` in LRvdLinden/app.lrvdlinden.standr.
  2026-12-12: `Standr-Socials-2026-12-12.zip`: vierkante reel 1080×1080 (19 s, MP4 met stille audio) plus dezelfde animatie als GIF (600×600, 15 fps) en omslag, met `posts.md` (caption, hashtags, alt-tekst) en de HTML-bron. Bron: `social/standr-reel-2026-12-12/` in LRvdLinden/app.lrvdlinden.standr.
  2026-12-12 (2): `Standr-Socials-2026-12-12-2.zip`: dezelfde map plus de gewone reel 1080×1920 (9:16, 19 s), GIF 540×960 en omslag 1080×1920.
  2026-12-12 (3): `Standr-Socials-2026-12-12-3.zip`: beide reels (1080×1080 en 1080×1920, nu 22 s) en GIF's met een extra scène "Live verbruik via HomeWizard".
- `Standr/OG/`: OG-afbeelding van standr.lrvdlinden.app per datum (zip én uitgepakte map), Nederlands.
  2026-12-11: `Standr-OG-2026-12-11.zip` plus de map `Standr-OG-2026-12-11/`: `home-nl.png` (1200×630, homepage; ook gebruikt door /android/, /support/ en /privacy/), met `README.md` (pagina, taal, formaat, alt-tekst). Bron: de website-generator van standr.lrvdlinden.app (`gen/build.py`), gepubliceerd als `/og/home.png`.

De bronbestanden staan in de app-repo `LRvdLinden/app.lrvdlinden.standr` (`social/`); de website wordt als ZIP met een `/web`-map opgeleverd.

## Laadvrij
- `Laadvrij/AppStore/`: App Store-pakketten (zip én uitgepakte map).
  2026-12-29: versie 1.0.0 (build 2). Screenshots alleen in het Nederlands (de app is Nederlandstalig) voor iPhone 6,3" (1206×2622), 6,1" (1179×2556), iPad 13" (2064×2752) en Apple Watch (416×496), gemaakt van echte simulatoropnames; productpagina-beelden (header en zoekresultaten); teksten NL en EN; privacy, app-info en review-notities. Bron: `AppStore/` in LRvdLinden/app.lrvdlinden.laadvrij.
  2026-12-30: versie 1.0.0 (build 3). Zelfde apparaten, nu 10 beelden per iPhone/iPad (nieuw: "Plan je reis" en "Kies je eigen auto"), nieuwe productpagina-beelden, en teksten, privacy en review-notities bijgewerkt voor routeplanner, auto kiezen, scannen en storing melden.
  2026-12-30-2: versie 1.0.0 (build 6). Teksten NL en EN en review-notities bijgewerkt voor navigatie in de app, live verkeer, laadstops en CarPlay. Beelden ongewijzigd.
  2026-12-30-3: versie 1.0.0 (build 7). Naam "Laadvrij: laden en navigatie". Nieuwe beelden voor navigatie, drie routes, laadstops, file en aankomst, vernieuwde productpagina-beelden, en teksten NL en EN, privacy en review-notities voor de uitgebreide navigatie. Watch-beelden ongewijzigd.
  2026-12-31: versie 1.0.0 (build 9). CarPlay-navigatie: één regel in de beschrijving NL en EN en in de review-notities aangepast. Beelden ongewijzigd.
- `Laadvrij/OG/`: OG-afbeeldingen van laadvrij.lrvdlinden.app per datum (zip én uitgepakte map).
  2026-12-29: homepage, Android, support en privacy, alleen Nederlands, 1200×630. Bron: `tools/og.py` in LRvdLinden/app.lrvdlinden.laadvrij, gepubliceerd in `website/og/`.
- `Laadvrij/Forum/`: beelden en teksten voor het Homey Community-topic per datum (zip én uitgepakte map).
  2026-12-30: start-topic (Engels) met de navigatie-gif, iPhone-beelden en Homey-widgets. In `teksten/` het start-topic van v1.0.0 en de changelogs van v0.0.1, v0.0.2, v1.0.1 en v1.0.2; in `eerder/` de vier eerste forumbeelden van de Homey-app. Bron van de beelden: `website/assets/forum/` in LRvdLinden/app.lrvdlinden.laadvrij.
- `Laadvrij/Socials/`: uitlegfilms en postteksten voor Facebook per datum (zip én uitgepakte map).
  2026-12-30: uitleg van 45 seconden in het Nederlands, 4:5, als MP4 (1080×1350, 30 fps, zonder geluid) en GIF (540×675, 15 fps). `laadvrij-uitleg-nu` heeft "Binnenkort" bij de App Store-knop, `laadvrij-uitleg-appstore` niet en is voor na de goedkeuring. `laadvrij-facebook.md` heeft een tekst per versie en de alt-tekst. Bron in `bron/`: `uitleg.html` is de tijdlijn (los te openen in de browser), `render.py` en `gif.sh` maken de films. Beelden: echte opnames van build 7, de navigatie van de homepage en de Homey-widgets uit LRvdLinden/app.lrvdlinden.laadvrij.
  2027-01-01: banners "Laadpaal vrij? Krijg een seintje" in het Nederlands voor Instagram/Facebook (1080×1080 en 1080×1350) en story (1080×1920), met `posts.md` (teksten en alt-teksten). Bron: `social/laadvrij-2027-01-01/` in de app-repo.
- `Laadvrij/CarPlay/`: aanvraag bij Apple voor CarPlay-navigatie per datum (zip én uitgepakte map).
  2026-12-30: antwoorden voor het aanvraagformulier (Engels) en drie screenshots: rijstroken en afritten, live verkeer en omleiden, routekeuze en laadstops. Bron: LRvdLinden/app.lrvdlinden.laadvrij, uitleg in `ios/CARPLAY.md`.

## Routevrij
- `Routevrij/AppStore/`: App Store-pakketten (zip én uitgepakte map).
  2027-01-01: versie 1.0.0 (build 1), in de stijl van Laadvrij. Beelden en teksten in het Nederlands en Duits voor iPhone 6,3" (1206×2622), 6,1" (1179×2556), iPad 13" (2064×2752) en Apple Watch (416×496), gemaakt van echte simulatoropnames; productpagina-beelden (header en zoekresultaten); privacy, app-info en reviewnotities (Engels). Bron: `AppStore/` in LRvdLinden/app.lrvdlinden.routevrij.
  2027-01-01-2: versie 1.0.0 (build 2). Beelden vernieuwd met de kaartknoppen en het hele routescherm, Watch-beelden in een Ultra 3 met tekst (422×514), privacytekst bijgewerkt.
- `Routevrij/OG/`: OG-afbeeldingen van routevrij.lrvdlinden.app per datum (zip én uitgepakte map).
  2027-01-01: homepage, Android, support en privacy, in het Nederlands en Engels, 1200×630. Bron: `tools/og.py` in LRvdLinden/app.lrvdlinden.routevrij, gepubliceerd in `website/og/`.
- `Routevrij/Socials/`: reel, GIF, banners en postteksten per datum (zip én uitgepakte map).
  2027-01-01: Instagram-reel (1080×1920, 35 s) met omslag, dezelfde film als Facebook-video (1080×1350) en GIF (540×675), banners "Navigeren zonder volger" voor Instagram/Facebook en story, en `posts.md`. Nederlands. Bron: `social/routevrij-2027-01-01/` in de app-repo.
- `Routevrij/CarPlay/`: aanvraag bij Apple voor CarPlay-navigatie per datum (zip én uitgepakte map).
  2027-01-01: antwoorden voor het aanvraagformulier (Engels), uitleg in het Nederlands en drie beelden. Alleen nodig als CarPlay Navigation App niet bij de App ID staat. Bron: `docs/carplay-aanvraag.md` in LRvdLinden/app.lrvdlinden.routevrij.

## Paalvinder
- `Paalvinder/AppStore/`: App Store-pakketten (zip én uitgepakte map).
  2027-01-01: versie 1.0.0 (build 2), in de stijl van Routevrij. Beelden in het Nederlands voor iPhone 6,3" (1206×2622), 6,1" (1179×2556), iPad 13" (2064×2752) en Apple Watch Ultra 3 in mockup met tekst (422×514), gemaakt van echte simulatoropnames; productpagina-beelden; teksten NL en EN, privacy, app-info en reviewnotities. Bron: `AppStore/` in LRvdLinden/app.lrvdlinden.hectometerpaal.
- `Paalvinder/Socials/`: reel, GIF, banners en postteksten per datum (zip én uitgepakte map).
  2027-01-01: Instagram-reel (1080×1920, 32 s) met omslag, dezelfde film als Facebook-video (1080×1350) en GIF (540×675), banners "Weet altijd waar je staat" voor Instagram/Facebook en story, en `posts.md`. Nederlands, voor na de goedkeuring in de App Store. Bron: `social/paalvinder-2027-01-01/` in LRvdLinden/app.lrvdlinden.hectometerpaal.
  2027-01-01-2: dezelfde set met het nieuwe app-icoon van build 2.
- `Paalvinder/OG/`: OG-afbeeldingen van hectometerpaal.lrvdlinden.app per datum (zip én uitgepakte map).
  2027-01-01: homepage, nu op de weg, waar ben ik, alle wegen en Android, alleen Nederlands, 1200×630. Bron: `web/og/` en `tools/og.py` in de app-repo.
  2027-01-01-2: Android-beeld met het nieuwe app-icoon, de rest gelijk.

## Martijn Poppen
- `Martijn Poppen/OG/`: OG-afbeeldingen van homey.martijnpoppen.nl (Homey-apps van Martijn Poppen) per datum. `MartijnPoppen-OG-2026-12-30.zip`: homepage en 22 app-pagina's, elk in NL en EN, 1200 × 630 JPG, met README (pagina, taal, alt-tekst). Bron: `scripts/make_og.py` in `LRvdLinden/web-martijn-poppen`.

## WeerZo
- `WeerZo/OG/`: OG-afbeeldingen van weerzo.lrvdlinden.app per datum (zip én uitgepakte map).
  2027-01-02: homepage (ook privacy en support), weer per plaats, radar, waarschuwingen en download/Android, alleen Nederlands, 1200×630 JPG, met README (pagina, taal, alt-tekst). Bron: `tools/og/maak_og.py` en `web/og/` in LRvdLinden/app.lrvdlinden.weerzo.
- `WeerZo/AppStore/`: App Store-pakket voor versie 1.0.0 (build 10), eerste pakket. 2027-01-02: `WeerZo-AppStore-2027-01-02.zip` met screenshots alleen nl-NL voor iPhone 6,3" (1206×2622) en 6,1" (1179×2556) (7 stuks), iPad 13" (2064×2752, 5) en Mac (2880×1800, 2, MacBook-mockup), de productpagina-beelden (header 5244×2950 en 3840×1646, zoekresultaten 5244×2950, 3840×2560 en 1920×1280) met het icoon Glaswolk, de teksten NL en EN in `metadata/`, privacytekst NL en EN, review-notities (Engels met Nederlandse kopie; contact nog TODO) en `app-info.md` (categorie Weer, leeftijd 4+, privacylabel, toegankelijkheid). De schermen zijn opnames van de website weerzo.lrvdlinden.app (zelfde ontwerp, alleen Nederlands), niet van de iOS-app; Apple Watch-screenshots ontbreken nog. Bron: `source/` in de zip (Playwright + Pillow); niet in de app-repo.
