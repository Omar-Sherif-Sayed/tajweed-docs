# The application on televisions (2026-12-31)

**Status: the repository [`tajweed-tv`](https://github.com/Omar-Sherif-Sayed/tajweed-tv) is made and on GitHub; no code is written** ([session](../sessions/2026-12-31-knowledge-kin-tv.md)). Nothing here was tried on a television.

**The author's answers (2026-12-31):** a new repository, `tajweed-tv`. His television is a TCL of about 2024 with Google's Android: Google TV is the first system. ☐ Its exact Android version, from the television's own settings. ⏸ What the first version holds (§5).

## 1. Can one application run on every television?

No. A television runs only the applications of its own system, and there are four families. Older and unbranded televisions run none; a small box or stick (Google TV, Fire TV) gives them one.

| Televisions | System | What it runs | What we have |
| --- | --- | --- | --- |
| Samsung | Tizen | a web application, packaged (`.wgt`) | the web application, with a television layout |
| LG | webOS | a web application, packaged (`.ipk`) | the same |
| Sony, TCL, Xiaomi, Philips … and the boxes | Android TV, Google TV | an Android application | `tajweed-android`, when it exists |
| Amazon Fire TV | Android; the newest devices another system (☐ to read) | an Android application | the same |
| Apple TV | tvOS | a Swift application | `tajweed-ios`, when it exists |

The age of the television decides what its web engine can do. Samsung publishes its own list: Chromium 69 on the televisions of 2020, 85 on 2022, 108 on 2024, 130 on 2026
([Samsung](https://developer.samsung.com/smarttv/develop/specifications/web-engine-specifications.html)). LG, from an outside list (☐ LG's own page): 68, 87 and 108 for the same years. Angular's own supported browsers are recent ones, so
**the televisions of 2024 and later come first**; the older ones need a simpler page, tried before it is promised.

## 2. What a television needs that the web does not have today

- **The remote control:** every page moved through with four arrows, OK and Back, with the chosen thing clearly marked.
- **Reading from three metres:** larger letters, less on a page, nothing at the very edge.
- **What suits it:** the recitation with its ayah large on the screen, the radio, the prayer times and the adhan's screen, the adhkar of the morning and evening, a page of the mushaf. Long books, notes and the dictionary stay on the phone and the computer.
- Typing with a remote is slow: lists before search.

## 3. Where each part lives

| Part | Where | Why |
| --- | --- | --- |
| Google TV, Android TV, Fire TV | `tajweed-tv`, folder `google-tv/`, **the first** | Kotlin and Compose for TV; the author's television. It does not wait for the phone's application |
| Samsung and LG | `tajweed-tv`, folder `web-tv/`, later | its own pages, packages and store files; it shares the backend, the texts and the drawings, not the pages |
| Apple TV | no new repository: a target of `tajweed-ios` | the same reason |

**Before all of it, the cheapest step:** the phone and the web send the sound or the picture to the television (Google Cast, AirPlay). It needs no television application, but Google Cast's library in the web page contacts Google: ☐ to weigh against «no trackers».

## 4. When

After the web is released. Order: Google TV, then Samsung and LG, then Apple TV. ☐ Whether the phone and the television share one entry and one application id in Google Play. Each store has its own account, review and rules (☐ to read, with their costs, on the day).

## 5. Question for the author

The first version: only recitation, radio, prayer times and adhkar, as in §2?
