# App Store-pakket Routevrij 1.0.0 (2)

Zelfde opbouw en stijl als het pakket van Laadvrij.

- `metadata/` teksten in het Nederlands en Duits (indeling van fastlane deliver), privacytekst en reviewnotities (Engels, met Nederlandse kopie). Bron: `tools/teksten.py`
- `app-info.md` algemene gegevens, privacylabels, leeftijd en toegankelijkheid
- `screenshots/` en `marketing/` beelden, ook in het Nederlands en Duits. De app zelf heeft vier talen; Léon koos voor de winkel alleen deze twee. Nederlands is de hoofdtaal, dus andere landen zien de Nederlandse pagina. Bron: `tools/beelden.py`, met echte simulatoropnames uit de werkstroom Schermen

Het scherm met de meldingen staat alleen in de Nederlandse set: er staat een flitser op, en die kun je alleen in Nederland melden.

## Checklist
1. Zet de server voor Routevrij live (branch `routevrij-server` van Laadvrij). Zonder die versie werken de andere talen, Vlaanderen en melden in België en Duitsland niet.
2. Zet de website online: Apple opent de privacy- en supportpagina.
3. Vul per taal de velden uit `metadata/<taal>` in.
4. Neem App Privacy, leeftijd en Content Rights over uit `app-info.md`.
5. Plak `metadata/review_information/notes.txt` bij App Review → Notes. Zet "Sign-in required" uit.
6. Vul je telefoonnummer en e-mailadres voor Apple zelf in.
7. CarPlay staat in de teksten: het recht staat aan bij de App ID. Controleer dat de build is gemaakt met `CARPLAY = True`.
8. Upload de beelden en kies de build.

## Apple Watch
`screenshots/<taal>/watch-ultra-3/`: vijf beelden van 422 x 514 (Ultra 3) per taal, met getekende Watch, kop en regel. Apple wil één Watch-maat, in alle talen gelijk. Alleen deze opnieuw maken: `python3 AppStore/tools/beelden.py <map> watch`.
`reserve/<taal>/watch-zonder-kader/`: dezelfde schermen zonder kader en tekst (416 x 496), voor als App Review daarom vraagt.
