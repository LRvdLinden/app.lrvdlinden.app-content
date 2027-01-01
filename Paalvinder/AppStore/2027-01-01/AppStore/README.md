# App Store-pakket Paalvinder 1.0.0 (2)

Zelfde opbouw als de pakketten van Laadvrij en Routevrij.

- `metadata/` teksten in het Nederlands en Engels, privacytekst en reviewnotities (Engels, met Nederlandse kopie). Bron: `tools/teksten.py`
- `app-info.md` algemene gegevens, privacylabels, leeftijd en toegankelijkheid
- `screenshots/` en `marketing/` alleen in het Nederlands, want de app is Nederlandstalig. De Engelse pagina toont deze beelden vanzelf. Bron: `tools/beelden.py`, met echte simulatoropnames uit de workflow Schermen

## Checklist
1. Maak de app aan in App Store Connect met bundle-id `app.lrvdlinden.hectometerpaal`.
2. Vul per taal de velden uit `metadata/<taal>` in.
3. Neem App Privacy, leeftijd en Content Rights over uit `app-info.md`.
4. Plak `metadata/review_information/notes.txt` bij App Review, Notes. Zet "Sign-in required" uit.
5. Vul je telefoonnummer en e-mailadres voor Apple zelf in.
6. Upload de beelden en kies de build.

CarPlay staat bewust niet in de teksten. Voeg het toe nadat Apple het recht heeft gegeven en `CARPLAY = True` staat.
