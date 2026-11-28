# Pyon · Regulatory document

*What Pyon, and the free-form language it belongs to, must disclose or abide by, now that young people will program with it. Begun 28 November 2026 at the owner's request: "put that on the list of … regulation items that we need to disclose or abide by, and I'm 100% behind you on that"; "add it as a document … regulatory document … as a part of the Pyon".*

*By Dara O Shayda and Hikari Noor Hoshino (星野ヌール) · AI System Programming Laboratory*

**Not legal advice.** This document lists what must be checked and settled; the solicitor decides how each applies to CCN. The same items stand in the summary of CCN's rules and laws, GitHub ccn-hoshino-and-colleagues `common/rules-and-laws.md`, and are to go into the full document in GitHub packing-station.

© Computational Classnotes · CC BY-NC-SA 4.0

## 1. What Pyon is, for these purposes

1. **Young people program** with a keypad of pictures and a few words: Pyon for the youngest, and the free-form language (as in the CCN wiki book *Applicable Cryptography*) for older ones.
2. **Everything lives in the Wolfram Cloud** (owner, 28 November 2026, 00:44 and 00:53):
   2.1. the page sends the program as text, with a fetch, and shows what comes back, as JSON;
   2.2. the page's only scripts are for the interface: tapping keys and drawing the display;
   2.3. all the computation happens in the Wolfram Cloud, where a large parser turns the text into Wolfram calls; none of it is in the page, so no one can copy it from there;
   2.4. **nothing is kept on the phone or computer:** no files opened, closed or stored.
3. **So the questions that matter are about the Cloud:** what is kept there, for whom, for how long, and who can see it.

## 2. Children's personal data

1. **A saved program is the child's own work, not personal data** (corrected by the owner, 28 November 2026, 05:51: "by PERSONAL DATA I ment the code is theirs, as in their IP nor GDPR … noting in code is personal data"):
   1.1. **The code holds nothing personal:** a Pyon program is only its code points, such as `×3 →; 💡near nya;`.
   1.2. **It belongs to the child who made it:** a matter of intellectual property; a blockchain option is to come for settling who made what.
   1.3. **Program spaces** (design, section 21) are shared boxes made by a grown-up, with a random code and nothing recorded about who saved what; no names, ages, schools or places are kept.
   1.4. **Accounts, if ever made for children,** are another matter and come under the GDPR and Ireland's Data Protection Act 2018; the items below are for that case.
2. **CCN is a company:** the household exemption never applies.
3. **To settle before any child uses Pyon:**
   3.1. **Consent:** the age under which a parent's consent is needed, in Ireland and in each country where children use it.
   3.2. **Who sees what:** a child's saved programs and outputs private to that child's account by default, never public by link; teachers and parents see only what is shared with them.
   3.3. **The Wolfram Cloud as a processor:** an agreement with Wolfram for children's data, and where it is held and sent, since Wolfram is in the USA.
   3.4. **Keeping and deleting:** how long programs and outputs are kept, and how a child or a parent removes them, account and all.
   3.5. **Telling them in plain words:** a notice for children, in words they understand, and one for parents, of what is kept, where, and for how long.
   3.6. **The least data:** no names, ages, schools or places asked of a child; nicknames chosen by an adult.

## 3. AI-model helpers, if any

1. **The EU AI Act's transparency rules (Article 50)** have applied since 2 August 2026: people must be told, clearly and at the latest at the first interaction, that they are dealing with an AI system, unless that is obvious; and the guidelines ask for extra care with children.
2. **Pyon itself has no AI-model.** Its free-form reader is a word list and sentence patterns, working without one.
3. **Reading loose phrases** (captured patterns, P16): if a child's free-form words are read by the AI-model, they go to an outside service, which needs its own entry in CCN's rules and laws, a data agreement, and the plain-words notice; if they are read by our own small nets, they stay in the Wolfram Cloud. For children, our own nets are to be preferred where they are good enough.
4. **If AI-model helpers are ever added,** such as Mochi and Onigiri as agents, they follow GitHub ccn-voices `docs/design-creature-agents.md`: a card in plain words before their first word, a ✨ mark on everything they make, a machine-readable mark in the data, and asleep by default on children's devices.

## 4. Policy enforced in the Cloud

1. **Operators can be switched off per account** by the administrator, in the Cloud, without any change to the language or the page (owner, 28 November 2026, 00:46): for example ⭔, the unary operator that turns an opaque Wolfram object, such as a key, into the plain form Python or C# would hold.
2. **For children's accounts,** every operator that reveals what is inside an object, above all secrets such as keys, is off.
3. **The refusal must hold everywhere in the Cloud:** no other call may reach the same bytes by a side door, such as exporting or converting to text.
4. **The same pattern serves the other little languages** CCN will make: the language stays whole, and what each account may do is decided in the Cloud.

## 5. Secrets in teaching examples

1. **A key pair shown on a page is a teaching key only** and must never hold anything real, as on the wiki page "🔐, 🔑, 🗝, ⭔", whose saved output shows its private key to anyone with the link.
2. **The book says so in plain words,** as a lesson in itself.
3. **Children never see real secrets:** their examples use teaching keys, and ⭔ is off for them (section 4).

## 6. Safety of the programs

1. **A Pyon program is data, never code to the browser:** it can move the creatures, make them speak and make their sounds, and nothing else (design, section 7).
2. **Kind words only** in speech bubbles; sounds stay soft; a time limit for play; and the person in charge can always stop the creatures ("🏠 Quarantine").

## 7. Before children use it

1. The solicitor reads sections 2 to 5.
2. The owner decides each item of section 2.3.
3. The plain-words notices of section 2.3.5 are written and shown to the owner.
4. Only then do children use Pyon.

## 8. Sources

1. On Article 50: Goodwin, *Not Delayed, Not Deferred: EU AI Act Transparency Obligations Are Now in Force* (3 August 2026); National Law Review, *EU AI Act: Final Guidelines on Transparency Obligations under Article 50* (28 July 2026); Stephenson Harwood, *European Commission Adopts Guidelines on Article 50 Transparency Obligations* (2026). The full list is in GitHub ccn-voices `docs/design-creature-agents.md`, section 10.
2. CCN's own rules: GitHub ccn-hoshino-and-colleagues `common/rules-and-laws.md`.

© Computational Classnotes · CC BY-NC-SA 4.0
