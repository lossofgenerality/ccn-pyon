<img src="../ccn-brand-stacked.png" alt="Computational Classnotes" width="180">

# Mochi and Onigiri in 3D (VRM 1.0)

*Made 3 December 2026 at the owner's request: "design a 3D version of both characters with tiny feet (stubs) in .vrm format". By Dara O Shayda and Hikari Noor Hoshino (星野ヌール) · AI System Programming Laboratory.*

![Turnaround](turnaround.png)

| File | What |
|---|---|
| `mochi.vrm` | Mochi: a round cream body, pink-lined ears, her curled tail, big shining eyes, cheeks, a small smile, and two tiny stub feet |
| `onigiri.vrm` | Onigiri: a rice-ball body, white ears, closed smiling eyes, the nori wrapped under the base with its orange dot, a little "w" mouth, and two tiny stub feet |
| `mochi.png`, `onigiri.png` | the thumbnails embedded in each file (1024 × 1024) |
| `turnaround.png`, `expressions.png` | the views and the expressions, as three-vrm draws them |

## What is inside each file

1. **VRM 1.0** (binary glTF 2.0 with `VRMC_vrm`, `VRMC_materials_mtoon` and `VRMC_springBone`); 0 errors and 0 warnings in the Khronos glTF validator; loads in three-vrm 3.6.
2. **A full humanoid skeleton** (19 bones: hips, spine, chest, neck, head, both arms and hands, both legs, feet and toes), so that VTubing and avatar apps can drive it. The **stub feet** sit on the foot bones and move with the legs; the arm bones are inside the body, since the creatures have no arms in their drawings.
3. **Expressions** (the VRM presets): blink, blinkLeft, blinkRight, aa, ih, ee, ou, oh, happy, surprised, relaxed, sad, angry: eyes that close, curve into ^ ^ or widen, and a mouth that opens for speech.
4. **Spring bones:** the ears sway, and Mochi's tail swings.
5. **The cel-shaded look** of the 2D drawings (MToon), with soft outlines; colours as in Pyon's own drawings (`src/pyon.html`, `art/poses.svg`).
6. **Small and light:** about 0.64 m tall, under a megabyte each.
7. **Licence in the file:** VRM Public License 1.0 with CC BY-NC-SA 4.0: anyone may use them as avatars, personally and non-commercially, with credit; redistribution and changes allowed under the same terms.

## Using them

1. **VTubing apps** that read VRM 1.0 (for example VSeeFace, Warudo, VNyan, or VTube apps on phones): load the file as an avatar.
2. **VRoid Hub, cluster, Unity (UniVRM 0.110 or later), Blender (the VRM add-on)**: import as VRM 1.0.
3. **The web:** three.js with `@pixiv/three-vrm`.

## Pictures for VRoid Hub

Every picture of each model, from the documents and the tests (all on one page: [`vroid-hub/index.html`](vroid-hub/index.html); zips beside it), one file each with its caption and the copyright line under the picture, and a list of where each comes from: [`vroid-hub/mochi/`](vroid-hub/mochi/README.md) (38 pictures) and [`vroid-hub/onigiri/`](vroid-hub/onigiri/README.md) (30). The thumbnail (01 of each) is the cover. The VRoid Hub descriptions and tags: [`vroid-hub/descriptions.md`](vroid-hub/descriptions.md).

## How they were made

Stage by stage, with pictures: [`docs/how-mochi-and-onigiri-became-3d.md`](../../docs/how-mochi-and-onigiri-became-3d.md) (web page and PDF beside it). Every function of the code has its manual page, sections 3vrm and 3vrmfig of [the Pyon manual](../../docs/man/html/index.html).

## In the Wolfram Language

The same two avatars, built by the notebook [`tools/ff_makevrm.nb`](../../tools/ff_makevrm.nb): [`wolfram/mochi.vrm`](wolfram/mochi.vrm) and [`wolfram/onigiri.vrm`](wolfram/onigiri.vrm). The same JSON (but for the generator's name and the last digits of a few colours), every integer the same, and every float the same but for a few hundred near-zero numbers that differ by less than 10⁻¹⁴ m; three-vrm draws them pixel for pixel the same. The write-up: [`docs/how-mochi-and-onigiri-became-3d-wolfram.md`](../../docs/how-mochi-and-onigiri-became-3d-wolfram.md); the manual: section 3vrmwl.

## Making them again

`python3 tools/vrm-figures.py --work /tmp/vrm-figures` draws the pictures and thumbnails; `python3 tools/make-vrm.py --thumbs /tmp/vrm-figures/thumbs` builds both files from code (shapes, skeleton, skin weights, morph targets, materials, springs and metadata). Change the shapes or colours there, never in the files.

---
© Computational Classnotes · CC BY-NC-SA 4.0
