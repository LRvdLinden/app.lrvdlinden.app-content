# App-informatie Laadvrij

## Algemeen
| Veld | Waarde |
| --- | --- |
| Bundle ID | `app.lrvdlinden.laadvrij` |
| SKU | `laadvrij` |
| Apple ID | TODO: staat in App Store Connect zodra de app is aangemaakt |
| Primaire taal | Nederlands |
| Talen in de app | alleen Nederlands |
| Versie | 1.0.0 (7) |
| Platforms | iPhone en iPad (iOS 17), Apple Watch (watchOS 10) |
| Categorie | Navigation, want de kern is een paal vinden en erheen rijden. Tweede: Travel |
| Prijs | gratis, geen aankopen of reclame |
| Beschikbaarheid | advies: alleen Nederland, want de palen staan allemaal in Nederland. Zet Zwitserland zeker uit, vanwege de flitswaarschuwingen |
| Licentie | standaard-EULA van Apple |
| Versleuteling | alleen standaard HTTPS (`ITSAppUsesNonExemptEncryption` = NO) |

## Rechten op inhoud (Content Rights)
Ja, de app toont inhoud van derden:
- status en tarieven: open data van het Nationaal Dataportaal Wegverkeer (NDW), zonder sleutel. Bronvermelding staat in Instellingen;
- autogegevens: Open EV Data, MIT-licentie met naamsvermelding. Die staat in de app bij Mijn auto en Instellingen;
- wegen, flitspalen, verkeerslichten en laders buiten Nederland: © OpenStreetMap-bijdragers (ODbL). De route wordt berekend door FOSSGIS;
- verkeer en bruggen: NDW, in Duitsland Autobahn GmbH;
- parkeergarages: open data van RDW en het Nationaal Parkeerregister;
- landsgrens: CBS en Kadaster via PDOK (CC BY 4.0);
- kaart, zoeken, Rondkijken en de route in de reisplanner: MapKit van Apple.

TODO: Léon bevestigt in App Store Connect dat hij deze gegevens mag gebruiken, na een blik op de voorwaarden van NDW.

## Leeftijdsclassificatie
Alles op "None" / "No". Een storing melden kan alleen met zes vaste keuzes, dus zonder eigen tekst of foto. Onderweg melden kan met zeven vaste keuzes, ook zonder tekst, foto of naam: geen geweld, kansspelen, medische inhoud, chat, door gebruikers gedeelde inhoud, reclame of vrije webtoegang. Links openen buiten de app. Verwachte uitkomst: 4+.

## App Privacy
Kies **Yes, we collect data**. Tracking: **nee**.

| Gegeven | Apple-type | Gekoppeld aan identiteit | Tracking | Doel |
| --- | --- | --- | --- | --- |
| Meldingscode (push-token) | Identifiers: Device ID | nee | nee | App Functionality |
| Gevolgde palen, dagen en tijden | Other Data: Other Data Types | nee | nee | App Functionality |
| Plek van een melding op de weg | Location: Precise Location | nee | nee | App Functionality |
| Soort melding op de weg en stem | User Content: Other User Content | nee | nee | App Functionality |
| Storingsmelding: paal, soort en tijd, met een code per paal | User Content: Other User Content | nee | nee | App Functionality |
| Versleutelde vorm van het IP-adres, tegen misbruik | Other Data: Other Data Types | nee | nee | App Functionality |

Onderbouwing:
- De server bewaart deze gegevens zolang iemand meldingen aan heeft. Dat is langer dan nodig voor één verzoek, dus volgens Apple is het "verzamelen". Daarom hoort ook de tweede regel erbij.
- Er is geen account, naam of e-mailadres. Daarom niet gekoppeld.
- Appversie, build, soort toestel en taal gaan mee bij het push-token, voor meldingen over een nieuwe versie. Dat valt onder dezelfde twee regels.
- **Locatie: Precise Location opgeven.** Meldt iemand iets op de weg, dan bewaart de server de plek hooguit 24 uur. De plek voor een route, verkeer, Meerijden of parkeren beantwoordt de server direct en bewaart hij niet.
- **Palen en laadpassen in iCloud: niet opgeven.** Die staan in de iCloud van de gebruiker.
- **Camera: niet opgeven.** Het beeld blijft op het toestel; de tekst uit een QR-code wordt opgezocht en niet bewaard.
- Auto, accu, Thuis, Werk, ritten en parkeerplek blijven op het toestel. De route voor het navigeren komt van onze server, die hem opvraagt bij FOSSGIS. De reisplanner vraagt de route bij Apple Kaarten op.
- Bij een storingsmelding telt de server per dag met een versleutelde vorm van het IP-adres, hooguit twee dagen bewaard. Dat valt onder Other Data Types.
- Tarief- en drukteverzoeken worden beantwoord en niet bewaard.
- Er zitten geen SDK's van derden in de app.

`ios/App/PrivacyInfo.xcprivacy` noemt dezelfde vier soorten gegevens.

## Toegankelijkheid
Op basis van de code, niet getest op een toestel. Geef in App Store Connect pas iets op nadat je het zelf hebt geprobeerd.

| Functie | In de code | Nu opgeven |
| --- | --- | --- |
| Dark Interface | eigen donkere kleuren, instelbaar bij Weergave | ja, na een korte controle |
| Differentiate Without Color Alone | status staat altijd als woord of getal bij de kleur | ja, na een korte controle |
| VoiceOver | labels op icoonknoppen, pinnen en grafiek | nee, eerst testen |
| Larger Text | letters schalen mee, maar enkele kaarten hebben een vaste hoogte | nee |
| Voice Control, Sufficient Contrast, Reduced Motion | niet volledig aangetoond | nee |
| Captions, Audio Descriptions | niet van toepassing | nee |
