# App-informatie Routevrij

## Algemeen
| Veld | Waarde |
| --- | --- |
| Bundle ID | `app.lrvdlinden.routevrij` |
| SKU | `routevrij` |
| Apple ID | TODO: staat in App Store Connect zodra de app is aangemaakt |
| Primaire taal | Nederlands |
| Talen in de app | Nederlands, Duits, Frans, Engels |
| Versie | 1.0.0 (1) |
| Platforms | iPhone en iPad (iOS 17), Apple Watch (watchOS 10) |
| Categorie | Navigation, want de app wijst de weg. Tweede: Travel |
| Prijs | gratis, geen aankopen of reclame |
| Beschikbaarheid | advies: Nederland, België en Duitsland. Zet Zwitserland zeker uit, vanwege de flitswaarschuwingen |
| Licentie | standaard-EULA van Apple |
| Versleuteling | alleen standaard HTTPS (`ITSAppUsesNonExemptEncryption` = NO) |

## Rechten op inhoud (Content Rights)
Ja, de app toont inhoud van derden:
- wegen en flitspalen: © OpenStreetMap-bijdragers (ODbL). De route wordt berekend door FOSSGIS;
- verkeer en bruggen: open data van NDW, in Duitsland Autobahn GmbH, in Vlaanderen het Vlaams Verkeerscentrum;
- parkeergarages: open data van RDW;
- kaart en zoeken: MapKit van Apple.

De bronnen staan in de app bij Instellingen en op de supportpagina.

TODO: Léon bevestigt in App Store Connect dat hij deze gegevens mag gebruiken.

## Leeftijdsclassificatie
Alles op "None" / "No". Onderweg melden kan met zeven vaste keuzes, zonder tekst, foto of naam. Geen geweld, kansspelen, medische inhoud, chat, reclame of vrije webtoegang. Links openen buiten de app. Verwachte uitkomst: 4+.

## App Privacy
Kies **Yes, we collect data**. Tracking: **nee**.

| Gegeven | Apple-type | Gekoppeld aan identiteit | Tracking | Doel |
| --- | --- | --- | --- | --- |
| Plek van een melding op de weg | Location: Precise Location | nee | nee | App Functionality |
| Soort melding op de weg en stem | User Content: Other User Content | nee | nee | App Functionality |
| Meldcode die elke dag verandert, en de versleutelde vorm van het IP-adres, tegen misbruik | Other Data: Other Data Types | nee | nee | App Functionality |

Onderbouwing:
- Alleen wat bij een melding hoort, bewaart de server langer dan nodig voor één verzoek: hooguit 24 uur, een geblokkeerde code 30 dagen.
- Er is geen account, naam of e-mailadres. Daarom niet gekoppeld.
- **Plek voor route, verkeer, Meerijden en parkeren: geen apart gegeven.** De server beantwoordt die direct en bewaart ze niet. Er gaat geen toestelcode mee.
- **Push-token: niet opgeven.** De app gebruikt geen push via een server; de herinnering om te vertrekken is een lokale melding.
- **Geluid: niet opgeven.** Inspreken gebeurt op de iPhone of via Apple. Wij krijgen geen geluid.
- Thuis, Werk, favorieten, routes, ritten en parkeerplek blijven op het toestel.
- Er zitten geen SDK's van derden in de app.

Let op: `ios/App/PrivacyInfo.xcprivacy` noemt nu alleen de eerste twee. Voeg daar Other Data Types toe, zodat het gelijk is aan deze tabel, net als bij Laadvrij.

## Toegankelijkheid
Op basis van de code, niet getest op een toestel. Geef in App Store Connect pas iets op nadat je het zelf hebt geprobeerd.

| Functie | In de code | Nu opgeven |
| --- | --- | --- |
| Dark Interface | eigen donkere kleuren, instelbaar bij Weergave | ja, na een korte controle |
| Differentiate Without Color Alone | meldingen en rijstroken hebben een teken of tekst bij de kleur | ja, na een korte controle |
| VoiceOver | labels op icoonknoppen | nee, eerst testen |
| Larger Text | letters schalen mee, maar het rijscherm heeft een bovengrens | nee |
| Reduced Motion | op enkele plekken | nee |
| Voice Control, Sufficient Contrast | niet volledig aangetoond | nee |
| Captions, Audio Descriptions | niet van toepassing | nee |
