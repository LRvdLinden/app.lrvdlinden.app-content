# App-informatie Paalvinder

## Algemeen
| Veld | Waarde |
| --- | --- |
| Bundle ID | `app.lrvdlinden.hectometerpaal` |
| SKU | `hectometerpaal` |
| Apple ID | TODO: staat in App Store Connect zodra de app is aangemaakt |
| Primaire taal | Nederlands |
| Talen in de app | Nederlands |
| Versie | 1.0.0 (2) |
| Platforms | iPhone en iPad (iOS 17), Apple Watch (watchOS 10) |
| Categorie | Navigation, want de app laat zien waar je bent. Tweede: Travel |
| Prijs | gratis, geen aankopen of reclame |
| Beschikbaarheid | advies: alleen Nederland, want de app werkt alleen daar. België en Duitsland kunnen erbij voor mensen die hier rijden |
| Licentie | standaard-EULA van Apple |
| Versleuteling | alleen standaard HTTPS (`ITSAppUsesNonExemptEncryption` = NO) |

## Rechten op inhoud (Content Rights)
Ja, de app toont inhoud van derden: palen, wegen en maximumsnelheden zijn open data van Rijkswaterstaat, verkeer is open data van NDW en de kaart is MapKit van Apple. De bronnen staan in de app bij Instellingen.

TODO: Léon bevestigt in App Store Connect dat hij deze gegevens mag gebruiken.

## Leeftijdsclassificatie
Alles op "None" / "No". Geen geweld, kansspelen, medische inhoud, chat, reclame of vrije webtoegang. Links openen buiten de app. Verwachte uitkomst: 4+.

## App Privacy
Kies **Yes, we collect data**. Tracking: **nee**.

| Gegeven | Apple-type | Gekoppeld aan identiteit | Tracking | Doel |
| --- | --- | --- | --- | --- |
| Willekeurig nummer en pushcode, alleen met meldingen aan | Identifiers: Device ID | nee | nee | App Functionality |
| Gekozen wegen, trajecten en soorten meldingen | User Content: Other User Content | nee | nee | App Functionality |

- **Locatie: niet opgeven.** Het zoeken gebeurt op het toestel. Alleen het wegnummer gaat naar de server, om verkeer op te halen.
- Er is geen account, naam of e-mailadres. Er zitten geen SDK's van derden in de app.
- `ios/App/PrivacyInfo.xcprivacy` noemt dezelfde twee gegevens.

## Toegankelijkheid
Op basis van de code, niet getest op een toestel. Geef in App Store Connect pas iets op nadat je het zelf hebt geprobeerd.

| Functie | In de code | Nu opgeven |
| --- | --- | --- |
| Dark Interface | eigen donkere kleuren, instelbaar bij Weergave | ja, na een korte controle |
| Differentiate Without Color Alone | meldingen hebben een teken en tekst bij de kleur | ja, na een korte controle |
| VoiceOver | labels op icoonknoppen en het bord | nee, eerst testen |
| Larger Text | letters schalen mee, het bord zelf niet | nee |
| Reduced Motion | op enkele plekken | nee |
| Voice Control, Sufficient Contrast | niet volledig aangetoond | nee |
| Captions, Audio Descriptions | niet van toepassing | nee |
