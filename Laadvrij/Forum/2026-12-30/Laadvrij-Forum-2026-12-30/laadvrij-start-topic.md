![xlarge|690x482](upload://k8fpPtpEuzvmpMKyU11nyLRoRua.png)


# **Laadvrij**

Is the public charge point around the corner free, or is another car plugged in? Laadvrij brings public charge points in the Netherlands to your Homey Pro. Add the one on your street as a device and see how many spots are free, what a kWh costs and when that last changed. Then let your home do something with it. Blink a lamp when a spot opens up, have a speaker tell you the charge point is full and which one nearby is free, or check on your way out if it is usually quiet at this hour. Laadvrij shows the status only. It does not reserve a spot or start charging.

---

### Highlights

- **Charge point as a device**: status, free spots, total spots, price per kWh, start fee, price per minute, maximum power, last change and a fault alarm
- **Charge point group**: put the charge points in your street together and see if any of them is free
- **Charge points nearby**: follow all public charge points around a place, within 200 to 3,000 metres, including the nearest and the cheapest free one
- **Flow cards**: 18 triggers, 13 conditions and 11 actions
- **Seven widgets** for your dashboard
- **Timeline notifications**: for a free spot, a full charge point with a tip nearby, or a reported fault, with quiet hours
- **Your own rate**: have a contract with a fixed price? Laadvrij can show that price instead
- **Languages**: all 13 Homey languages

---

### Widgets

![Six Laadvrij widgets with example data|690x418](https://laadvrij.lrvdlinden.app/assets/forum/laadvrij-homey-widgets.png)

- **My charge point**: status, price and a button to get an alert when a spot opens up
- **Charge point tile**: a compact version for a full dashboard
- **Charge point group**: every charge point in your group at a glance
- **Charge point list**: charge points nearby, nearest or cheapest first
- **Price today**: the price per hour, if it changes during the day
- **Busy hours**: how busy it usually is, per day and hour
- **Charge points nearby**: a map with free and occupied charge points

---

### Flow cards

**When...**
- A spot became free, or the charge point is completely free
- The charge point is full (with a free charge point nearby as a tip), or has been full for a while
- The number of free spots changed
- A connector of a type became free
- The price, start fee or price per minute changed, or the price drops below a value
- A fault was reported
- A charge point in the group became free, or the whole group is full
- A charge point nearby became free, everything nearby is full, the cheapest one changed, or the lowest price drops below a value

**And...**
- The charge point, a connector type or a number of spots is free
- At least a number of charge points in the group or nearby are free
- The price per kWh, start fee, price per minute or lowest price nearby is lower than a value
- The price changes during the day
- It is usually quiet or busy at this hour

**Then...**
- Tell me when a spot becomes free (once, for up to 8 hours), or stop watching
- Find the nearest or the cheapest free charge point
- Find a free fast charger near an address
- Make a list of free charge points as text, for a notification or a speaker
- Search around an address, coordinates or your Homey, and set the distance
- Refresh the charge point now

The *Find* cards give you tags for the rest of your Flow, such as name, distance, price and a route link.

---

### Laadvrij on your phone: with navigation

Laadvrij is also a free app for iPhone, iPad, Apple Watch and Android. It shows you a free charge point and takes you there, without switching to another app.

![Laadvrij navigation: lane guidance, a faster route around a jam and arriving at a free charge point|600x322](https://laadvrij.lrvdlinden.app/assets/forum/laadvrij-navigatie.gif)

**What the apps do**
- **Navigation**: drive to a charge point or any other address, also abroad, with spoken directions
- **Lanes and exits**: see in time which lane you need, including lanes closed by a red cross
- **Live traffic**: jams, accidents, breakdowns and roadworks in the Netherlands and Germany. If another road saves at least 3 minutes, it takes you around
- **Charging stops**: choose your car, enter your battery level and see if you will make it, or where to charge on the way
- **Charge point full?** If yours fills up while you are driving, you get a free one nearby as a suggestion
- **Alerts**: a notification as soon as a spot opens up at your charge point or in your street
- **Prices and busy hours**: what a kWh costs, also with your own charge card, and when it is usually quiet
- **Widgets** on your home screen, on both iPhone and Android

![Laadvrij navigation on iPhone|690x340](https://laadvrij.lrvdlinden.app/assets/forum/laadvrij-iphone-navigatie.png)

![Laadvrij on iPhone: status, map, trip planner and prices|690x348](https://laadvrij.lrvdlinden.app/assets/forum/laadvrij-iphone.jpg)

| | iPhone, iPad, Apple Watch | Android |
|---|---|---|
| **Get it** | Coming soon to the App Store | [Download from the website](https://laadvrij.lrvdlinden.app/android/) |
| **In the car** | Charge points on CarPlay, the route opens in Apple Maps | Navigation on Android Auto. Turn on *Unknown sources* in its developer settings first |
| **Alert checks** | Every minute, by our server | Every minute while you wait, otherwise about every 15 minutes |

The phone apps are in Dutch.

---

### Getting started

1. Install the test version on your Homey Pro.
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