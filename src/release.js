// Pyon · the release: Install and Update, shared by the game (index.html) and the welcome page (welcome.html).
// tools/build.py puts this file, unchanged, in place of the RELEASE-JS marker in both pages, so there is one copy of the code.
// Install (common/app-delivery.md, 1): the browser's own install offer where there is one (Chrome, Edge, Android);
//   otherwise the steps for that device (iPhone and iPad: Share, then Add to Home Screen); "Installed" when running installed.
// Update (common/app-delivery.md, 7): reinstalls the app inside itself on a click; offline nothing is changed; never while a
//   story plays; it also looks for a new release when opened, when brought back to the screen and every half hour, and then
//   offers "Update now"; it never reloads by itself. The build compared is the one stamped in sw.js.
// © Computational Classnotes · CC BY-NC-SA 4.0
const PyonRelease = (() => {
  const RELEASE = "Pyon 1.0a1", CACHE_PREFIX = "pyon-", FROM = "pyon-update-from";
  const SITE = new URL("./", location.href).href;
  const months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  const buildDate = (b) => { const m = /^(\d{4})\.(\d{2})\.(\d{2})-(\d{2})(\d{2})$/.exec(b); return m ? `${+m[3]} ${months[m[2] - 1]} ${m[1]}, ${m[4]}:${m[5]} UTC` : b; };
  let build = "unbuilt", busy = () => false, onChange = () => {};
  const versionLine = (b = build) => `${RELEASE} · build ${b} · ${buildDate(b)}`;

  // the status line: a small notice at the top, for a few seconds; a tap takes it away
  let sayEl = null;
  function say(text, ms = 4000) {
    if (!sayEl) { sayEl = document.createElement("p"); sayEl.className = "upd-say"; sayEl.setAttribute("role", "status"); sayEl.setAttribute("aria-live", "polite");
      sayEl.addEventListener("click", () => { sayEl.hidden = true; }); document.body.append(sayEl); }
    sayEl.textContent = text; sayEl.hidden = false; clearTimeout(say.t); say.t = setTimeout(() => { sayEl.hidden = true; }, ms);
  }

  // ---------- Install ----------
  let offer = null;
  const installed = () => matchMedia("(display-mode: standalone)").matches || navigator.standalone === true;
  addEventListener("beforeinstallprompt", (e) => { e.preventDefault(); offer = e; onChange(); });
  addEventListener("appinstalled", () => { offer = null; say("Pyon is installed: look for Mochi and Onigiri among your apps."); onChange(); });
  function installHelp() {
    const ua = navigator.userAgent, ios = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
    if (ios) return "On iPhone and iPad: tap Share (the square with an arrow), then Add to Home Screen, then Add.";
    if (/SamsungBrowser/.test(ua)) return "In Samsung Internet: tap ≡, then Add page to, then Home screen.";
    if (/Firefox/.test(ua) && /Android/.test(ua)) return "In Firefox: tap ⋮, then Install (or Add to Home screen).";
    if (/Safari/.test(ua) && !/Chrome|Chromium|Edg/.test(ua)) return "In Safari on a Mac: File, then Add to Dock.";
    if (/Android/.test(ua)) return "In Chrome: tap ⋮, then Install app (or Add to Home screen).";
    return "In Chrome or Edge: click the install icon at the right of the address bar, or ⋮, then Cast, save and share, then Install page as app.";
  }
  async function install() {
    if (installed()) return say("Pyon is already installed: this is the app.");
    if (offer) { offer.prompt(); const r = await offer.userChoice.catch(() => null); offer = null; onChange();
      if (r && r.outcome === "accepted") say("Installing Pyon…"); return; }
    say(installHelp(), 12000);
  }
  const installLabel = () => (installed() ? "Installed ✓" : "Install");

  // ---------- Update ----------
  let justUpdated = null, newer = "";
  if (/[?&]reinstall=/.test(location.search)) {
    try { justUpdated = sessionStorage.getItem(FROM) || ""; sessionStorage.removeItem(FROM); } catch (e) { justUpdated = ""; }
    window.history.replaceState(null, "", location.pathname + location.hash);   // window.: the game's own `history` is its undo list
  }
  async function reinstall() {
    if (location.protocol === "file:") return say("Updating needs the app's web address.");
    if (busy()) return say("A story is playing: stop it first, then update.");
    say("Updating…", 15000);
    try { const r = await fetch(location.pathname + "?pyon-net=" + Date.now(), { cache: "no-store" }); if (!r.ok) throw new Error(String(r.status)); }
    catch (e) { return say("No connection: the app was not changed. Try again online."); }
    const own = [...new Set(performance.getEntriesByType("resource").map((e) => e.name.split("#")[0]).filter((u) => u.startsWith(SITE)))];
    own.push(location.href.split(/[?#]/)[0], SITE, SITE + "index.html", SITE + "welcome.html", SITE + "sw.js", SITE + "manifest.webmanifest");
    try { for (const k of await caches.keys()) if (k.startsWith(CACHE_PREFIX)) await caches.delete(k); } catch (e) { /* no caches */ }
    try { const regs = await navigator.serviceWorker?.getRegistrations?.(); for (const r of regs || []) if (r.scope.startsWith(SITE)) await r.unregister(); } catch (e) { /* none */ }
    await Promise.all(own.map((u) => fetch(u, { cache: "reload" }).catch(() => {})));
    try { sessionStorage.setItem(FROM, build); } catch (e) { /* private mode */ }
    location.replace(location.pathname + "?reinstall=" + Date.now() + location.hash);
  }
  let told = "";
  async function check() {
    if (location.protocol === "file:" || !navigator.onLine) return;
    try {
      const v = await (await fetch(SITE + "sw.js?pyon-net=" + Date.now(), { cache: "no-store" })).text();
      const b = /const BUILD = '([^']+)'/.exec(v)?.[1] || "";
      newer = b && b !== build && build !== "unbuilt" ? b : "";
      onChange();
      if (newer && told !== newer && justUpdated === null) { told = newer; say(`A new release is ready\n${versionLine(newer)}\nTap Update now.`); }
      (await navigator.serviceWorker?.getRegistration?.(SITE))?.update().catch(() => {});
    } catch (e) { /* offline or unreachable: nothing to say */ }
  }
  const updateLabel = () => (newer ? "Update now" : "Update");

  function start(opts) {
    build = opts.build; busy = opts.busy || busy; onChange = opts.onChange || onChange;
    if (justUpdated !== null) say(`Updated\n${versionLine()}\n${!justUpdated || justUpdated === build ? "Already the newest" : "Was build " + justUpdated}`);
    if ("serviceWorker" in navigator && isSecureContext) navigator.serviceWorker.register("sw.js", { updateViaCache: "none" }).catch(() => {});
    onChange(); check();
    document.addEventListener("visibilitychange", () => { if (!document.hidden) check(); });
    setInterval(check, 30 * 60 * 1000);
  }
  return { RELEASE, versionLine, say, install, installed, installLabel, reinstall, updateLabel, hasNewer: () => !!newer, start };
})();
