# Cable Maps — App-informatie (2.0.1, build 202)

## Algemeen
- **Bundle ID:** nl.lrvdlinden.appSCMAPS
- **SKU:** nl.lrvdlinden.appSCMAPS (controleer in App Store Connect; bestaande SKU niet wijzigen)
- **Apple ID:** 1583422149
- **Primaire taal:** Dutch
- **Talen in de app:** English, Dutch, German, French, Spanish, Italian, Swedish, Norwegian Bokmål, Danish, Polish
- **Categorie:** Business (primair, zoals nu in de App Store) · Reference (secundair, voorstel: de app is naslag over infrastructuur)
- **Content Rights:** de app toont content van derden: de openbare Submarine Cable Map van TeleGeography (submarinecablemap.com). Bron staat vermeld in Instellingen.
- **Licentie:** Apple Standard EULA
- **Leeftijd (vragenlijst):** alle vragen "None/No". Let op: de app toont een website; onbeperkte webtoegang = **No** (links buiten submarinecablemap.com/telegeography.com openen in Safari, niet in de app) → 4+.

## App Privacy
- **Data Not Collected** door de app zelf.
- Aandachtspunt: de kaart is een website van TeleGeography in een WKWebView. Gebruikt die site eigen analytics, dan valt dat onder TeleGeography. Controleer bij twijfel of je dat in de labels wilt melden.
- `PrivacyInfo.xcprivacy`: UserDefaults (CA92.1), geen tracking.

## App Accessibility (alleen wat in de code zit)
| Functie | iPhone | iPad |
|---|---|---|
| Dark Interface | ✓ (eigen schermen: automatisch/licht/donker) | ✓ |
| Larger Text | ✓ (eigen schermen gebruiken Dynamic Type) | ✓ |
| Reduced Motion | ✓ (startscherm-animatie vervalt) | ✓ |
| VoiceOver | niet geclaimd (kaart is webcontent, niet volledig gecontroleerd) | niet geclaimd |
| Voice Control, Differentiate Without Color, Sufficient Contrast, Captions, Audio Descriptions | niet geclaimd | niet geclaimd |
