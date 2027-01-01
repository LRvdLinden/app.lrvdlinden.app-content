# CarPlay voor Routevrij: aanzetten of aanvragen

Uitgezocht op 1 januari 2027.

## Eerst dit: waarschijnlijk hoef je niets aan te vragen

Apple gaf jouw team (EU3UY476T6) op 31 december 2026 het navigatierecht voor Laadvrij. Apple zet zo'n recht op je **account**
en schrijft dat je het daarna bij elke app mag aanzetten die er echt bij past. Routevrij is een navigatie-app, dus dat past.

1. Ga naar developer.apple.com/account > Certificates, Identifiers & Profiles > Identifiers > `app.lrvdlinden.routevrij`.
2. Open het tabblad met de (extra) capabilities. Staat **CarPlay Navigation App** ertussen? Zet hem aan. Zet ook **Default Navigation App** aan. Klik op Save.
3. Klaar: ga verder bij "Na het aanzetten". Staat hij er niet bij, of noemt de brief van Apple alleen Laadvrij? Vraag het dan aan met de teksten hieronder.

## Aanvragen

1. Log in als Account Holder en open https://developer.apple.com/contact/carplay/
2. Vul je organisatie in, kies **Navigation** en vul de teksten hieronder in.
3. Lees de voorwaarden (CarPlay Entitlement Addendum), ga akkoord en verstuur.
4. Bewaar de bevestigingsmail met het zaaknummer. Staan je teksten daar leeg in? Een andere ontwikkelaar meldde dat in oktober 2026. Stuur ze dan als antwoord op die mail.

Het formulier heeft vijf velden, gelijk aan dat van de goedgekeurde aanvraag voor Laadvrij (30 op 31 december 2026): **App type**, **Tell us about your app**, **What specific CarPlay features do you plan to implement?**, **App Store URL (optional)** en **Screenshots**. Een vaste wachttijd noemt Apple niet.

- App type: **Navigation (turn-by-turn directions)**
- App Store URL: leeg laten zolang de app niet live is
- Screenshots: de drie beelden uit `Routevrij/CarPlay/` in LRvdLinden/app.lrvdlinden.app-content

### Losse gegevens, alleen als Apple erom vraagt

| Veld | Invullen | Uitleg |
|---|---|---|
| App name | `Routevrij` | De naam zoals in App Store Connect |
| Bundle ID | `app.lrvdlinden.routevrij` | |
| Team ID | `EU3UY476T6` | |
| App type / category | `Navigation` | Kies precies één soort; Apple staat geen twee soorten in één app toe |
| Entitlement | `com.apple.developer.carplay-maps` | Alleen als erom gevraagd wordt |
| Countries | `Netherlands, Belgium, Germany` | |
| Languages | `Dutch, German, French, English` | |
| Website | `https://routevrij.lrvdlinden.app` | Pas invullen als de site online staat |
| App Store link | `Not yet on the App Store. Version 1.0.0 is in preparation.` | Is de app al live, zet hier dan de link |

### Tell us about your app

Wat de app is, in gewone woorden.

```
Routevrij (app.lrvdlinden.routevrij, team EU3UY476T6) is a free turn-by-turn navigation app for iPhone, iPad and Apple Watch. It guides drivers in the Netherlands, Belgium and Germany with spoken directions, lane guidance and live traffic, in Dutch, German, French and English.

Navigation is the app's only purpose. The driver picks a destination, compares up to three routes and is guided there. Routevrij warns about traffic jams, accidents and hazards on the road and suggests another route when that saves time. Live traffic covers the Netherlands, Flanders and motorways in Germany.

Privacy is what sets the app apart. There are no accounts, no ads, no analytics and no purchases. Route and traffic requests do not contain a device identifier, and we do not store routes.

Our team (EU3UY476T6) received the CarPlay navigation entitlement on December 31, 2026 for our app Laadvrij (app.lrvdlinden.laadvrij). Routevrij is a separate app for all drivers, with the same navigation engine and CarPlay interface.
```

### What specific CarPlay features do you plan to implement?

Wat de bestuurder op het autoscherm kan doen. Dit komt rechtstreeks uit de code.

```
In CarPlay the driver can:

- Choose a destination from home, work, favorites and recent places, type an address, or say where to go.
- Find a gas station, parking, a supermarket or a restaurant nearby.
- Compare routes with travel time, delay, tolls and ferries, and start guidance.
- Follow turn-by-turn directions with upcoming maneuvers, lane guidance, road names, arrival time and remaining distance.
- Accept or decline a faster route.
- Add a stop along the route, skip the next stop, mute the voice, show the route overview, pause or end the trip.
- Drive without a destination and still be warned about what is ahead on the road.
- Report a traffic jam, accident or hazard, and confirm whether a report is still correct.

On iOS 17.4 and later the app provides navigation metadata (maneuver type, junction, exit and road name) so the vehicle can show guidance in the instrument cluster or head-up display. Lane metadata is added on iOS 18 and later.
```

### How the app follows the CarPlay guidelines

Vul dit in bij "additional information", of plak het onder de vorige tekst.

```
- The app is designed primarily for navigation and provides turn-by-turn directions with upcoming maneuvers.
- The CarPlay window only draws the map. Maneuvers, lanes, estimates, alerts and buttons all use CarPlay templates.
- Every CarPlay flow can be completed on the car's screen. The app never asks the driver to pick up iPhone.
- Guidance stops immediately when mapTemplateDidCancelNavigation is called.
- Voice prompts follow the audio session's promptStyle and stay silent during calls and Siri.
- The microphone is only on while the voice control template is visible and the driver says a destination.
- When the car disables the keyboard, search switches to voice input.
- No ads, games, social features, messages or payments.

Templates used: map, list, search, voice control and alert. The template depth stays within the limit of 5.

Speed camera alerts are available in the Netherlands only and are off by default.
```

### Data sources

Alleen als ernaar gevraagd wordt.

```
Map: Apple MapKit. Address search: Apple MapKit. Routes: OpenStreetMap data, through the FOSSGIS routing service and our own server. Traffic: open data from NDW (Netherlands), Autobahn GmbH (Germany) and the Flemish Traffic Centre (Belgium). Reports: Routevrij users.
```

## Na het aanzetten

1. Maak bij Profiles een nieuw profiel voor `app.lrvdlinden.routevrij` (App Store Connect), ná het aanzetten van de capability. Een ouder profiel kent CarPlay niet.
2. Controleer of in `ios/maak_project.py` `CARPLAY = True` staat. Dat is nu zo. Draai daarna `python3 ios/maak_project.py`.
3. Archiveer in Xcode. Het project ondertekent automatisch. Apple schrijft voor CarPlay een zelfgekozen profiel voor. Klaagt Xcode, of verschijnt de app niet in CarPlay? Zet dan bij het target Routevrij "Automatically manage signing" uit en kies het nieuwe profiel. Het project opnieuw maken zet dit terug.
4. Test met CarPlay Simulator of in een auto: kiezen, zoeken, inspreken, rijden, omleiding, melding, stoppen, en met de iPhone op slot.
5. Maak schermafbeeldingen van CarPlay voor App Review en lever in via App Store Connect, net als elke andere app.

**Nog geen recht, maar wel uitgeven?** Zet `CARPLAY = False` in `ios/maak_project.py` en draai het script. De rest van de app werkt gewoon. Haal CarPlay dan ook uit de App Store-tekst.

## Notitie voor App Review

Plak dit bij App Review Information > Notes. Verwijs alleen naar schermafbeeldingen of video als je ze ook toevoegt.

```
Routevrij is a turn-by-turn navigation app. No account or login is needed.

CarPlay uses the navigation entitlement (com.apple.developer.carplay-maps). To test: connect CarPlay, open Routevrij and tap "Destination". Type an address or choose a place, pick a route and tap Start. Test destination in the Netherlands: Dam 1, Amsterdam.

Location is used to guide the driver, also in the background during a trip. Background audio is used for spoken directions. Microphone and speech recognition are only used when the driver taps the microphone in CarPlay to say a destination. We recommend granting this permission on iPhone first, under Settings > Navigation > In the car.

Speed camera alerts only work in the Netherlands and are off by default.
```

## Nog nakijken

- De code geeft altijd "rechts rijden" door aan de auto (`trafficSide = .right` in `CarPlayAfslag.swift`). Dat klopt voor Nederland, België en Duitsland, niet voor het Verenigd Koninkrijk en Ierland. Noem die landen daarom niet in de aanvraag.
- De uitgebreide meldingen in België en Duitsland werken pas als de nieuwe serverversie online staat.

## Bronnen

- [Apple: Preparing your iOS app for CarPlay development](https://developer.apple.com/documentation/carplay/preparing-your-ios-app-for-carplay-development): aanvragen, capability bij elke passende app, profiel
- [Apple: CarPlay](https://developer.apple.com/carplay/) en het [aanvraagformulier](https://developer.apple.com/contact/carplay/)
- [Apple: CarPlay Developer Guide](https://developer.apple.com/download/files/CarPlay-Developer-Guide.pdf): richtlijnen voor navigatie-apps, sjablonen, publiceren
- [Ontwikkelaarsforum: lege velden in de bevestigingsmail](https://developer.apple.com/forums/thread/850341)
- `ios/CARPLAY.md`, en de eerdere aanvraag van Laadvrij: `ios/CarPlay-aanvraag.txt` in die repo (voor het laadrecht)
