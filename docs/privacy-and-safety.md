<img src="../art/ccn-brand-stacked.png" alt="Computational Classnotes" width="180">

# Pyon · ぴょん · privacy and safety

*Pyon 1.0a1, a preview for grown-ups · updated 2 December 2026 · not legal advice: for the solicitor to check*

By Dara O Shayda and Hikari Noor Hoshino (星野ヌール)  
AI System Programming Laboratory

## 1. In plain words

1.1. **Pyon asks for nothing about you:** no name, no account, no age, no e-mail, no place.

1.2. **Pyon keeps nothing about you:** no cookies and no local storage on your device, and nothing in the CCN Cloud. The only things kept are the app's own files, so that it opens offline, and, for the moment of an update only, the build being replaced (in the tab's session storage, removed at once), so that it can say what changed.

1.3. **Pyon sends only the story:** when ▶ is tapped, the tiles of the story, as Pyon's code points, the size of the square and where the creatures start, to PyonKernel in the CCN Cloud, which reads it and sends back what to play. You can see exactly what is sent in the grown-ups' corner, under *What is sent to the CCN Cloud*. You can choose that nothing is sent at all: *Read by: this page*.

1.3a. **Your child will not be messaged by anyone in Pyon** (owner, 2 December 2026, 01:45). Pyon has no chat, no messages, no friends lists, no other players and no way for anyone to reach a child through it.

1.3b. **Your child will not be shown anything other than the Pyon game** (owner, 2 December 2026, 01:45): no adverts, no videos, no other games and no links to other sites in the game. The only links to anything else are to Pyon's own guides, in the grown-ups' corner (held, not tapped) and in the parents' section of the welcome page.

1.4. **No advertising, no tracking, no analytics, no third parties:** the page reaches only its own site and the CCN Cloud.

1.5. **A story is its maker's own work,** not personal data (our regulatory paper, section 2.1, kept privately).

## 2. Who it is for, in this release

2.1. **Pyon 1.0a1 is a preview for grown-ups:** parents, teachers and developers. It is not yet released for children to use on their own.

2.2. **Before children use it,** our regulatory paper's section 7 is settled: the solicitor reads its sections 2 to 5; the owner decides each item of its section 2.3; and notices in plain words for children and for parents are written and shown to the owner.

2.3. A grown-up may of course show Pyon to a child, beside them, as with any page.

## 3. What makes it safe by design

3.1. **A story is data, never code:** PyonKernel reads only Pyon's own symbols and words; a story can move the creatures, make them speak and make their little sounds, and nothing else.

3.2. **Every story ends:** at most four lines in the strip, six tiles a line, nine times a line; PyonKernel reads at most twelve lines and eighty steps.

3.3. **The page is locked down:** a strict Content Security Policy lets it run only its own script and style, and reach only its own site and the CCN Cloud. It has no forms that send anything, loads no fonts, pictures or scripts from elsewhere, and opens nothing in a frame.

3.4. **The grown-ups' corner is held, not tapped,** so that a child does not open it by chance; links to these guides are only there.

3.5. **No chat with an AI model** is in this release.

## 4. The CCN Cloud

4.1. PyonKernel runs in the CCN Cloud account `ccn`, which holds only what the public reaches and nothing of CCN's private work.

4.2. The CCN Cloud is CCN's licensed copy of the Wolfram Cloud, run by Wolfram Research in the United States. Like any web server, it receives the address of the device that calls it; PyonKernel itself records nothing.

## 5. Updating and offline

5.1. The app's own files are kept on the device so that it opens offline; the CCN Cloud's answers are never kept. The Update button replaces the app's files and nothing else.

## 6. Contact

6.1. Computational Classnotes, through GitHub lossofgenerality/ccn-pyon.

---
© Computational Classnotes · CC BY-NC-SA 4.0
