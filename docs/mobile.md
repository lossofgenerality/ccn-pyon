<img src="../art/ccn-brand-stacked.png" alt="Computational Classnotes" width="180">

# Pyon · ぴょん · on every device

*Pyon 1.0a1, a preview for grown-ups · updated 2 December 2026*

By Dara O Shayda and Hikari Noor Hoshino (星野ヌール)  
AI System Programming Laboratory

## 1. The decision: one installable web app, no store builds

*CCN's standing decision for every app (GitHub ccn-hoshino-and-colleagues, `common/app-delivery.md`; first made for CCN Project Management, 28 November 2026). Pyon follows it.*

1.1. Pyon is a progressive web app: one page, at https://lossofgenerality.github.io/ccn-pyon/ (the welcome page, with simple steps for children and parents, is https://lossofgenerality.github.io/ccn-pyon/welcome.html), which installs on iPhones, iPads, Android phones and tablets, Windows, macOS, Linux and ChromeOS, with its own icon and window, and opens and plays offline.

1.2. There are no store builds, because:

1.2.1. the reading of stories already runs in the CCN Cloud, in PyonKernel, so a native build would only wrap the same page;

1.2.2. each store adds a review, a developer account, signing keys to keep, and another release to test and support for every change;

1.2.3. a store build lags behind every fix, while the installed web app takes each release through its Update button;

1.2.4. the stores' terms bring their own obligations, and an app for children brings more (Apple's Kids category, Google Play's Families policy); these go into Rules and laws before any store build.

1.3. **A store build is made only at the owner's word, as a later release:** for Google Play, a Trusted Web Activity of this page (Bubblewrap), signed with a key the owner keeps; for the App Store, a thin native shell (Capacitor) around the same files.

## 2. Installing

2.0. **The Install button** is on the welcome page and in the game, among the small round buttons beside the keypad's tabs (⬇). Where the browser can install by itself (Chrome, Edge, Android), it asks at once; elsewhere it says the steps for that device, as in the table. Installed, the button is hidden on the game and reads *✓ Installed* on the welcome page.

| Device | How |
|---|---|
| iPhone, iPad (Safari) | Open the page, tap **Share**, then **Add to Home Screen**, then **Add**. |
| Android (Chrome) | Open the page; tap **Install** when offered, or **⋮ → Install app** (on some phones, *Add to Home screen*). |
| Android (Samsung Internet) | **≡ → Add page to → Home screen**. |
| Windows, macOS, Linux, ChromeOS (Chrome, Edge) | The install icon at the right of the address bar, or **⋮ → Cast, save and share → Install page as app**. |
| macOS (Safari 17 and later) | **File → Add to Dock**. |

2.1. Installed, Pyon opens in its own window, without the browser's bars, with the icon of Mochi and Onigiri.

2.2. **Offline,** Pyon still opens and plays: when the CCN Cloud cannot be reached, the page reads the story itself, by the same rules as PyonKernel, and says so in the grown-ups' corner.

## 3. On a phone

| iPhone | Android | iPad |
|---|---|---|
| <img src="screenshots/iphone.png" alt="Pyon on an iPhone" width="200"> | <img src="screenshots/android.png" alt="Pyon on an Android phone" width="200"> | <img src="screenshots/ipad.png" alt="Pyon on an iPad" width="200"> |

3.1. **The stage** is at the top: Mochi and Onigiri, and, when the story has arrows, the square grid on which they walk.

3.2. **The story strip** is in the middle: the tiles of the story, ↺ to take back the last thing done, and ▶ to play.

3.3. **The keypad** is at the bottom: twelve keys, four a row, and three tabs that swap it: tricks, the square, and the lamps.

3.4. **The small round buttons beside the keypad's tabs:** **?** shows what every key does; **👋** opens the welcome page; **⬇** installs; **↻** updates; **⚙**, held for a second so that a child does not open it by chance, opens the grown-ups' corner. They sit off the stage, so the square has the whole stage (owner, 2 December 2026, 01:24).

3.5. Pyon is laid out for screens from 360 pixels wide, upright; the phone's notch and home bar are kept clear.

## 4. Updating: the Update button

<img src="screenshots/corner-phone.png" alt="The grown-ups' corner, with the Update button" width="260">

4.1. **Where:** in the game, the round **↻** beside the keypad's tabs; on the welcome page, and in the grown-ups' corner (hold ⚙), under the preview notice. In the corner and at the foot of the welcome page are the version, the build and the date it was made, for example *Pyon 1.0a1 · build 2026.12.02-0000 · 2 December 2026, 00:00 UTC*.

4.2. **What it does:** it reinstalls Pyon inside itself. It first checks the connection; **offline it changes nothing** and says *No connection: the app was not changed*. Online, it deletes Pyon's own offline copy, fetches every file afresh, reloads, and says *Updated*, with the version now running.

4.3. **What it keeps:** the installed icon, and the browser's own settings. Pyon stores nothing else on the device: its settings in the grown-ups' corner last while it is open.

4.4. **It never interrupts a story:** while a story is playing, it asks for it to be stopped first.

4.5. **A new release is noticed by itself** when Pyon is opened, when it is brought back to the screen, and every half hour: the buttons then read **Update now** (in the game, ↻ turns orange), a small orange dot appears on ⚙, and a notice says which release is ready. Pyon never reloads by itself.

## 5. On a computer

<img src="screenshots/wide-desktop.png" alt="Pyon in a computer's browser" width="520">

5.1. The page keeps the width of a phone in the middle of the window; the mouse taps the keys.

---
© Computational Classnotes · CC BY-NC-SA 4.0
