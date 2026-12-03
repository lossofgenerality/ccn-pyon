<img src="../art/ccn-brand-stacked.png" alt="Computational Classnotes" width="180">

# Pyon 1.0a1 · the release

*A preview for grown-ups · prepared 2 December 2026 · release planned for 2 December 2026*

By Dara O Shayda and Hikari Noor Hoshino (星野ヌール)  
AI System Programming Laboratory

## 1. What Pyon 1.0a1 is

1.1. **Version string:** `Pyon 1.0a1`, shown with the build and its date in the grown-ups' corner and at the foot of the page.

1.2. **Audience:** a preview for grown-ups (owner, 1 December 2026, 23:52): parents, teachers and developers. Not for children's own use until the regulatory paper's section 7 is settled (the operations papers, kept privately in GitHub cc-pyon-operations).

1.3. **Address:** https://lossofgenerality.github.io/ccn-pyon/ · **kernel:** https://www.wolframcloud.com/obj/ccn/PyonKernel

## 2. In this release

2.1. **The keypad page:** the stage, the story strip (four lines of six tiles), three keypads (tricks, the square, the lamps), the legend (?), the grown-ups' corner (⚙, held).

2.2. **The language:** lines; numbers that multiply a line; zero, the vanishing line; the dice; the lamps near, wall, home, lit and dark; who acts; the square grid with arrows, walls and paw prints.

2.3. **Installable on every device** (`docs/mobile.md`): web app manifest, icons (192, 512, maskable, Apple touch), screenshots narrow and wide, a service worker that keeps only the app's own files, safe-area insets, a layout from 360 pixels.

2.4. **Offline play:** when the CCN Cloud does not answer, the page reads the story itself by the same rules, and says so.

2.4a. **The welcome page** (owner, 2 December 2026, 00:53), `welcome.html`: simple steps for children and for parents, stories to try, a parade of Mochi and Onigiri in many poses (24, drawn by `tools/poses.py` from the game's own creatures), Play, Install and Update.

2.5. **Install and Update** (owner, 00:53: "needs an install and update"; `common/app-delivery.md`, 1 and 7): in the game's small round buttons beside the tabs, on the welcome page, and Update also in the grown-ups' corner; one shared code, `src/release.js`; reinstalls on a click; offline changes nothing; never during a story; finds a new release by itself and offers *Update now*.

2.6. **PyonKernel for `ccn`:** `kernel/ff_pyonkernel.nb`, one cell, `(*1*)`, id `de8aca6e-345c-4326-8964-f8e6f290a2e1`, `ping` and `read` only, the account guard; nothing stored, no key needed.

2.7. **The CCN Cloud's name:** the page says *CCN Cloud* everywhere, never *Wolfram*.

2.8. **The keys show who acts** (owner, 2 December 2026, 02:11 to 02:13): every key that pictures a creature is drawn by `tools/build.py` for Mochi, for Onigiri and for both, by swapping the body and keeping the key's face, pose and props; the keypad and the strip follow the line's creature.

2.9. **Again 🔁, the while loop** (design, section 23; owner, 2 December 2026, 02:38): on the lamps tab; read in the page and in PyonKernel (`ff_pyonkernel.nb` updated 2 December, 02:40; to be released again in `ccn` by the owner).

## 3. Held back

3.1. **Program spaces and saving:** their tab and settings are hidden (`SPACES_ON = false`), and PyonKernel has no saving modes, until the path scheme of design section 22 is settled.

3.2. **Eggs, swarms, free form by small nets:** the plan (the operations papers, kept privately in GitHub cc-pyon-operations).

## 4. The owner's steps, in order

4.1. **Release the kernel.** The request opens with the mode line, sent alone:

```
mode = ccn
```

then: signed in to `ccn`, open `/Volumes/Seagate Portable Drive/noor/Pyon/ff_pyonkernel.nb` fresh, evaluate its one cell (\*1\*), quit; sign back in to `ccn2`. The cell refuses to deploy anywhere but `ccn`. No keys to put.

4.2. **Check it:** `curl -s -X POST https://www.wolframcloud.com/obj/ccn/PyonKernel -d mode=ping` should answer `"release": "Pyon 1.0a1"`.

4.3. **Open the page on your phones** (iPhone, Samsung), install it (`docs/mobile.md`, section 2) and play a story; then hold ⚙, tap **▶ Try them**, and see that the notes say *Read by PyonKernel 2026-12-01 23:50*, not *this page*.

4.4. **The old kernel in `ccn2`** (`ccn2/PyonKernel`, the build of 28 November, 04:17) is no longer called by the page. Keep or delete it: yours to decide (Claude deletes nothing).

4.5. **Legal (for you and the solicitor):** the Pyon entry of the CCN legal register (GitHub ccn-IP-legals, register section 5) is drafted only when you give the word to push there; the trademark for Pyon, Mochi and Onigiri; the licence of the code (CC BY-NC-SA 4.0, which Creative Commons advises against for software); the regulatory paper's section 7 (kept privately in GitHub cc-pyon-operations), before children.

4.6. **Done, 2 December 2026, 01:04 to 01:06:** the owner put both keys and released the kernel in `ccn`. Checked at 01:07 as a stranger: `ping` answers *PyonKernel 2026-12-01 23:50*, *Pyon 1.0a1*, both keys found; `read` of `×2 ⤴ 💬; 0 💤;` is right; `save` is refused; a browser from Pyon's site is answered and one from another site refused. The live site (the game, the welcome page, the service worker, the manifest, the poses, a screenshot) is byte for byte the repository.

## 5. Tested before release

5.1. **PyonKernel** (on the Linux kernel, every cloud function blocked): in `ccn2` the guard refuses and nothing is deployed; in `ccn` it deploys; `ping` gives the release and `passkey_found`/`apikey_found` false; `read` of `×2 ⤴ 💬; 0 💤;` gives four steps and the second line done 0 times; Mochi → → then a lit near and stop gives two steps; `save` is refused as a bad mode.

5.2. **The notebook** (built on the Mac by the front end): one Input cell, `SyntaxQ` true, 15 `(*` and 15 `*)`, no `InitializationCell`, the address `obj/ccn/PyonKernel` in it.

5.3. **The page** (headless Chrome, 360 × 740 and 390 × 844): no script errors; the service worker installed and controlling; the manifest read; three tabs, the program space hidden; no sideways scrolling; ▶ with the CCN Cloud unreachable plays the story read by the page, with the note; **Update** online reinstalls, comes back clean (`?reinstall` removed), says *Updated … Already the newest*, and the service worker is registered again; **offline** the app reloads from its own copy, plays, and **Update** says *No connection: the app was not changed*; a newer build on the site turns the button into *Update now*, puts the dot on ⚙ and says which release is ready.

5.4. **The audit,** `tools/audit.py`: passed (the policy, `ccn` only, no *Wolfram* shown, nothing kept, no fingerprinting, the manifest's files, the build in both files).

5.5. **Not tested here:** Safari and Firefox, and real phones: your test of 4.3. The live kernel in `ccn`: after your step 4.1.

5.6. **Keys with spaces and quotes:** not applicable; this release takes no key.

---
© Computational Classnotes · CC BY-NC-SA 4.0
