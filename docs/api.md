<img src="../art/ccn-brand-stacked.png" alt="Computational Classnotes" width="180">

# Pyon · ぴょん · PyonKernel, every call

*Pyon 1.0a1 · `kernel/ff_pyonkernel.nb`, cell (\*1\*), id `de8aca6e-345c-4326-8964-f8e6f290a2e1` · updated 2 December 2026*

By Dara O Shayda and Hikari Noor Hoshino (星野ヌール)  
AI System Programming Laboratory

## 1. Where and what

1.1. **Address:** `https://www.wolframcloud.com/obj/ccn/PyonKernel`, in the CCN Cloud account `ccn`, which holds only what the public reaches (GitHub ccn-hoshino-and-colleagues, `common/cloud-accounts.md`).

1.2. **What it does:** reads a Pyon story and returns, as JSON, its lines and the steps the page plays. It stores nothing, writes nothing, deletes nothing and holds no AI key.

1.3. **Public:** both modes need no key, so that anyone may try Pyon. Browsers may call it only from Pyon's own pages (`https://lossofgenerality.github.io`); a call with another `Origin` is refused. A call with no `Origin` (for example `curl`) is read.

1.4. **How it is called:** `POST`, the parameters form-encoded (`application/x-www-form-urlencoded`), as the page does.

## 2. `mode=ping`

2.1. **Parameters:** none besides `mode`.

2.2. **Answer:**

| Field | Meaning |
|---|---|
| `kernel` | the deployment, `PyonKernel <date time>` (UTC) |
| `release` | `Pyon 1.0a1` |
| `grammar` | `pyon` |
| `public` | `true` |
| `origins` | the pages allowed to call it from a browser |
| `passkey_found`, `apikey_found` | `true` or `false` only: whether `Pyon/passkey` and `Pyon/apikey` exist. Neither is used in this release. Both were set by the owner on 2 December 2026, so both are `true`. |
| `grid` | `default` 6, `smallest` 3, `largest` 12 |
| `limits` | `chars` 2000, `lines` 12, `times` 9, `moves` 12, `steps` 80 |

2.3. **Try:** `curl -s -X POST https://www.wolframcloud.com/obj/ccn/PyonKernel -d mode=ping`

## 3. `mode=read`

3.1. **Parameters:**

| Name | Default | Meaning |
|---|---|---|
| `text` | `""` | the story: lines, each ending with `;`, in Pyon's code points (U+E100 to U+E1FF), their stand-ins (⤴ 💬 ×2 …) or loose words (jump, hop, ぴょん, nap, にゃ …) |
| `text_b64` | `""` | the same, as base 64 of UTF-8; used instead of `text` when given (the page sends this) |
| `grid` | 6 | the size of the square, 3 to 12 |
| `mochi_at`, `onigiri_at` | `1,1` and `4,1` | the starting squares, `x,y`, (0, 0) at the bottom left |

3.2. **Answer:**

| Field | Meaning |
|---|---|
| `kernel` | the deployment |
| `grid`, `start` | the grid used, and where both creatures began |
| `lines` | one entry a line: `line`, `text`, `who`, `numbers`, `dice` (the draws), `lamps` (each `lamp`; `lit`, `true` for the lamp 💡 and `false` for the dark lamp 🌑; and `value`, what it read, 1 or 0, before the line or before an again's first round), `times` (how many times it is done), `moves`, `unknown` (words not known), `pyon` (the line in stand-ins) |
| `steps` | one entry a move done: `line`, `round`, `tile`, `move`, `who`, `at` (where both creatures stand after it), `bump` (who met a wall) |
| `notes` | plain sentences: unknown words, empty lines, lines cut to nine times, stories cut to twelve lines or eighty steps |

3.3. **Worked examples:** `docs/how-pyon-reads.md` reads five stories and the kernel's answers key by key.

3.4. **Try:** `curl -s -X POST https://www.wolframcloud.com/obj/ccn/PyonKernel -d mode=read --data-urlencode 'text=×2 ⤴ 💬; 0 💤;'` gives four steps (jump, nya, twice) and a second line done 0 times.

## 4. Refusals

| When | Answer |
|---|---|
| any other mode | `Failure["BadMode", <|"Message" -> "mode is read or ping"|>]` |
| a browser on another site | `Failure["Forbidden", <|"Message" -> "Pyon is read only for its own pages"|>]` |

## 5. The page's own reader

5.1. The page carries a small reader that follows the same rules. It is used when *this page* is chosen in the grown-ups' corner, and whenever the CCN Cloud does not answer (offline, or the kernel unreachable), so that Pyon plays offline.

## 6. The release (the owner's)

6.1. **The account guard:** the cell deploys only when `PyonKernel` resolves to `https://www.wolframcloud.com/obj/ccn/`; elsewhere it says *Refused … Nothing was written.*

6.2. **The steps:** signed in to `ccn`, open `ff_pyonkernel.nb` fresh, evaluate its one cell, quit; sign back in to `ccn2`; check with `mode=ping` (section 2.3). No keys are needed for this release.

---
© Computational Classnotes · CC BY-NC-SA 4.0
