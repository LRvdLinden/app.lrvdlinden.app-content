# **Laadvrij**

Is the public charge point around the corner free, or is another car plugged in? Laadvrij brings public charge points in the Netherlands to your Homey Pro. Add the one on your street as a device and see how many spots are free, what a kWh costs and when that last changed. Then let your home do something with it. Blink a lamp when a spot opens up, have a speaker tell you the charge point is full and which one nearby is free, or check on your way out if it is usually quiet at this hour. Laadvrij shows the status only. It does not reserve a spot or start charging.

Version 1.0.0 has been submitted for review. Until it is approved, you can install it as a test version. Your feedback is very welcome.

---

### Highlights

- **Charge point as a device**: status, free spots, total spots, price per kWh, maximum power, last change and a fault alarm
- **Flow cards**: 5 triggers, 3 conditions and 4 actions
- **Widgets**: *My charge point* and *Charge points nearby*, a map with free and occupied charge points
- **Timeline notifications**: for a free spot, a full charge point with a tip nearby, or a reported fault, with quiet hours
- **Your own rate**: have a contract with a fixed price? Laadvrij can show that price instead
- **Languages**: all 13 Homey languages

---

### Flow cards

**When...**
- A spot became free
- The charge point is full (with a free charge point nearby as a tip)
- The number of free spots changed
- The price changed
- A fault was reported

**And...**
- The charge point is / is not free
- At least / fewer than a number of spots are free
- It is usually quiet / busy at this hour

**Then...**
- Tell me when a spot becomes free (once, for up to 8 hours)
- Stop watching for a free spot
- Find the nearest free charge point
- Find a free fast charger near an address (from 50, 100, 150 or 300 kW)

The two *Find* cards give you tags for the rest of your Flow: name, distance, free spots, power, price and a route link.

---

### Getting started

1. Install Laadvrij on your Homey Pro.
2. Add a new device and choose **Laadvrij**.
3. Search near your Homey, by street and town, or by the number on the sticker of the charge point.
4. Pick your charge point and add it.
5. Add the widgets to a dashboard and choose your notifications in the app settings.

> **Tip:** Is the charge point occupied? Tap *Tell me when free* in the *My charge point* widget. You get one alert as soon as a spot opens up, also during quiet hours.

---

### Good to know

- Laadvrij only covers public charge points in the Netherlands.
- Status comes from the open data of NDW, addresses from PDOK. Not every operator passes on a price or an up-to-date status.
- The condition *usually quiet* needs enough measurements for that charge point first. Until then the card reports that it is still being measured.
- The map widget uses Apple Maps. If the map cannot load, you see the same charge points as a list.
- Laadvrij is independent and not affiliated with NDW or any operator.

---

### Laadvrij on your phone

Laadvrij is also available as an app for Android. The version for iPhone, iPad and Apple Watch is coming soon. The phone apps and the website are in Dutch.

---

### Download

**[Download in the Homey App Store!](https://homey.app/a/app.lrvdlinden.laadvrij/test/)**

https://homey.app/a/app.lrvdlinden.laadvrij/test/

[Download Laadvrij for Android](https://laadvrij.lrvdlinden.app/android/)

https://laadvrij.lrvdlinden.app/android/

[Visit the Laadvrij website](https://laadvrij.lrvdlinden.app)

https://laadvrij.lrvdlinden.app

---

Encountering any **issues**? Help us help you by sending a detailed **report** via the mobile Homey app.

> More - apps - **Laadvrij** - settings wheel top right - send diagnostic report (include your email and issues in the input field for better assistance)

Questions, ideas or feedback? Reply in this topic.

---

💻 **Apps made by @LRvdLinden**

https://lrvdlinden.app

---

## Contribution

If you appreciate this app, fuel future development with a [PayPal contribution](https://lrvdlinden.app/donate), buy a round with [iDEAL](https://lrvdlinden.app/donate) or [Bunq.me](https://lrvdlinden.app/donate). Your support keeps the magic alive! ✨🚀
