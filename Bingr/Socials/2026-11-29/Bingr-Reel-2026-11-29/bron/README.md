# Bron van de Bingr-reel

Opnieuw maken (Python 3 met Playwright en Chromium, ffmpeg, numpy):

1. `python3 render.py bingr-reel-silent.mp4` rendert 900 frames (30 fps, 30 s) uit `reel.html`; de tijd wordt per frame gestuurd via `render(t)`.
2. `python3 make_audio.py beat.wav` maakt de zelfgemaakte beat (geen samples).
3. `ffmpeg -i bingr-reel-silent.mp4 -i beat.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest bingr-reel-1080x1920.mp4`
4. De cover komt uit `cover.html` (screenshot 1080x1920; de 1080x1350 is de middenuitsnede y 285 tot 1635).

De schermen in `assets/` zijn uitsneden uit de en-US App Store-screenshots in `LRvdLinden/iptv-ios-appletv` (`AppStore/screenshots/en-US`) en het app-icoon.
Pas in `render.py` het pad naar Chromium aan met de omgevingsvariabele `CHROME` als het niet automatisch gevonden wordt.
