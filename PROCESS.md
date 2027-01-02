# How the typeface was made

Hue Citadel Display is designed by Sao Nguyen. It began in a sketchbook, became vector drawings, and was then revised letter by letter.

The pictures show Sao's own drawings, as photos, screenshots or drawing files, and letters from the font files of the version named. Some screenshots are cropped or set side by side; the drawings in them are unchanged. Dates come from the project records and from the camera data of the photos.

## 1. Pencil sketches

Sao's main reference is *L'art à Huế* (1925), a book on the art and architecture of the city. The first sketch tries its ideas as letters: roof outlines, the stepped corner of a panel (circled), the flared stem, the roof as circumflex and the rosette as dot below.

![Pencil sketch of HUẾ and ĐẠI NỘI beside roof outlines and a panel with stepped corners](documentation/process/sketch.jpg)

The second one carries the same construction to S, G and the horn of Ư and Ơ. Both pages were photographed on 4 April 2025, twenty months before the first font.

![Pencil sketch of SÔNG and HƯƠNG, partly shaded, with guide lines](documentation/process/sketch-song-huong.jpg)

## 2. Vector drawings

Sao drew 23 capitals, 7 Vietnamese letters and 8 marks as vectors in Figma. The files are in [`sources/generator/drawings`](sources/generator/drawings).

![Sao's vector drawings: A C D E F G H I J L M N O P Q R S T U V X Y Z, Ă Â Đ Ê Ô Ơ Ư and the eight marks](documentation/process/drawings.png)

## 3. From drawing to font

The first font was built from these files. Since then the openings inside the letters have become wider, so the words stay clear at small sizes.

![HUẾ ĐẠI NỘI in draft 0.1 and in version 1.022](documentation/process/sketch-to-font.png)

## 4. On the canvas

Screenshots of Sao's working file, as trials and corrections were drawn. The red lines and circles are Sao's guides and notes.

### Figures, 28 December 2026

AI drafted the first figures. Sao redrew them in two rounds, with new forms for 4, 5, 6, 8 and 9. Later rounds changed them again.

![Two rows of figures 0 to 9, labelled Sao Revised 1 and Sao Revised 2](documentation/process/canvas-figures.png)

### J, K, Q and R, 30 December 2026

The letters as built above, and Sao's corrections below: even flares on the J, a straight stem on the K, the tail of the Q marked for a new trial, and the corner of the R measured against its opening.

![J K Q R before and after, with guides and circles](documentation/process/canvas-jkqr.png)

### Slant and level, 30 and 31 December 2026

The W takes the slant of the A. The cut of the G stands level with the corner of the C.

![A and W with slanted guides, and C and G with a level guide](documentation/process/canvas-slant-level.png)

### &, 31 December 2026

The new & built from the 6, step by step, with the 8 and the old & beside it.

![Outlines of 6, 8, the old & and the construction of the new &](documentation/process/canvas-ampersand.png)

### 1 and 4, 31 December 2026

The figures as built above, and Sao's version below: the 1 stands on a plain foot, tried with different slants, and the bar of the 4 reaches further to the right.

![11:41 twice, with guides through the 1 and the 4](documentation/process/canvas-one-four.png)

### Joints of Y, M, W and V, 2 January 2027

The letters beside the A, with level guides through the points where the strokes meet.

![Y, A, M, W and V with level guides through their joints](documentation/process/canvas-joints.png)

## 5. Revisions by hand

Sao tested each build and drew corrections over it. In the last column, the red line is the shape before.

### W: outer strokes that lean

The drafted W looked like an M upside down. Sao redrew it with slanted outer strokes.

![W: Sao's drawing, draft 0.3 and draft 0.4](documentation/process/revision-w.png)

### N: one straight edge

Sao's guides set the inner edge of the stem and the end of the diagonal on one vertical line.

![N: Sao's drawing, draft 0.4 and version 1.000](documentation/process/revision-n.png)

### Q: a slanted tail

After another trial, Sao drew the tail as one slanted stroke, starting at the edge of the opening.

![Q: Sao's drawing, version 1.003 and version 1.004](documentation/process/revision-q.png)

### &: an arm of its own

Sao built a new & from the shape of the 6, then added a short arm so that it does not read as an 8.

![Ampersand: Sao's drawing, version 1.014 and version 1.015](documentation/process/revision-ampersand.png)

### 1: a calm foot

Sao replaced a barbed foot with a plain bar and then made its ends less slanted. This 1 became the default in 1.016.

![Figure 1: Sao's drawing, version 1.014 and version 1.016](documentation/process/revision-1.png)

### A and M: lighter joints

In Light, Sao raised the opening of the A, so that its arms no longer get thicker toward the top, and flared the inner ends of the M. V, Y, X, Æ and N follow the same idea.

![A and M in Light: Sao's drawing, version 1.022 and version 1.023](documentation/process/revision-a-m.png)

## What AI did

Sao sketched the idea and drew the first letters and the marks. AI then did the manual work of extending the set: the additional Latin letters, built from the shapes of Sao's letters. It also generated rough versions of B, K and W, the figures, punctuation and signs, in the same style. Sao reviewed all of them and revised many. AI also wrote the code that builds the fonts. The direction and the design decisions are Sao's.

More in [the source notes](sources/README.md) and [release notes](RELEASE_NOTES.md).
