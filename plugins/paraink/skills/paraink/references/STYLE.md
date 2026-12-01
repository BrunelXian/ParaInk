# ParaInk style guide

## Decide what deserves the ink

Choose the object, relationship or anomaly the reader should notice first. Identify the comparison or condition
that makes it meaningful. A surprising response needs an ordinary response alongside it if the difference is the point.
Protect that evidence and the content the user requested when making room.

In a process diagram, let the drawings carry the explanation. For each step, first sketch the
action or state change. Show what enters, where it acts, or how the object looks afterward.
Use labels for names, quantities and conditions the drawing cannot convey. Aim for one or two
lines when a note is needed. Keep a longer explanation when shortening it would change the meaning.
If a stage has a heading, a paragraph and a sidebar, identify which claim a drawing could show.
Draw that relationship in place, then remove the prose that repeats it. Keep a side branch when
it carries a distinct process, such as material returning to an earlier step.

Read the figure alongside its surrounding text. Cut a heading that repeats the page title, a caption that merely
names an already labelled object, or interior marks that disappear without affecting recognition.
If several accents compete, give the focal feature more room, stronger ink, a larger label or a distinct hue.
Balance each group's detail density and visual weight with the whitespace around it.
A large pale area can attract more attention than a small dark mark.

Whitespace can separate steps. A short, quiet underline can tie a label to its group. Leave a gap below the letters.
At display size, stop when the objects are recognizable, their relationships are clear and each label has room.

## Compose around the relationship

- For a comparison, align corresponding features and use a common scale when magnitude matters.
- For a process, place each label by its state and lead the eye along the connector to the next state.
- For a spatial relationship, preserve relative placement. Put the explanation near the feature it describes.
- For feedback, give the return path room and land it at the object that actually receives it.

Group elements by their scientific relationship. Use a frame when enclosure conveys membership or a boundary. If spacing already groups the elements,
another frame can give a simple comparison the appearance of separate stages.
Keep peers comparable in visual weight and internal reading order.
After enlarging an illustration, recheck clearances above and below it, including nearby labels and borders.

## Control the pen

Use one quiet, visibly curved Bézier pen throughout the schematic. Review the main arrows,
return paths, dividers, container edges, icon silhouettes and major interior strokes together
at delivery size. A curved arrow beside a rigid box and an angular stock icon still reads as
three different hands. Where a stroke is free to bend, give it a shallow, legible sweep.
An SVG path with collinear control points will still read as straight; inspect the rendered stroke.

Set the alignment, attachment points and geometry first. Introduce variation where a pen can wander
without changing the interpretation, such as a free outline or an underline.
For a connector or divider, start with its two endpoints. Offset a quadratic control point from their chord
to give the stroke a shallow bow. For a longer return path, use a few cubic segments with a shared tangent
at each join. Size the bend so it reads at the intended width and clears nearby labels.
For a free outline, carry the tangent smoothly around the silhouette and through the closing join.
Use the stroke itself to convey the pen motion. Jitter, textures and drop shadows obscure that motion.

Keep straight walls, axes and directional vectors true to their geometry. Preserve the shape of physical
boundaries, the coordinates of data markers and the paths of measured or simulated curves.

Control the bow of a long edge separately from the way a stroke finishes.
For a hand-finished join, let one stroke end just shy of or slightly past the next at a few places. Leave the other joins clean.
Judge the size of the variation against the stroke width at final display size.
Align an arrowhead with the tangent of its final segment and place its tip at the intended endpoint.
After scaling a symbol, compare its rendered stroke with its neighbours and adjust the local width if it has grown heavy.

## Lettering

| Use | Starting face |
| --- | --- |
| English titles and short labels | Comic Neue |
| English body text and longer notes | Lato |
| Chinese text | LXGW WenKai (霞鹜文楷) |
| Japanese text, when needed | Klee One |

Measure the actual strings in the face and weight that will render. Check legibility at the intended width.
Treat the starting faces as preferences. For Simplified Chinese, prefer LXGW WenKai.
Confirm the font file's internal family, weight and coverage for the figure's actual text.
When Python measures labels, load the matching file explicitly and record the resolved face.
Open the exported SVG in the target renderer and inspect the fonts used for the glyphs,
including mixed-script labels (for example, Chrome DevTools' Rendered Fonts).
Record any substitutions. A declared CSS family or a successful Python measurement alone
cannot confirm the viewer's choice.

Keep labels editable as SVG text and tspan elements. For consistent rendering across machines,
embed the relevant licensed font or glyph subset with a data URL in an SVG @font-face rule
when the target viewer supports it. Check the specific font's redistribution and subsetting terms,
include its required notices, and recheck the exported SVG with the local face unavailable.
Regenerate subsets after editing labels. If a viewer substitutes a face, identify it in the handoff.

When a label crowds a neighbour, try shorter wording with the same scientific meaning, a line break or a change of layout.
Reduce that label's size only if it still reads comfortably alongside its peers.

## Paper & Ink Pastels／纸墨淡彩

| Base | HEX |
| --- | --- |
| Paper | `#FFFEFA` |
| Main ink | `#292D2B` |
| Secondary text | `#545C57` |
| Secondary outlines | `#A3B0AB` |

| Accent | Fill | Paired ink |
| --- | --- | --- |
| Blue | `#DFEBF3` | `#486675` |
| Green | `#E1EEDB` | `#426746` |
| Gold | `#FAEEC5` | `#80621E` |
| Violet | `#EAE2F3` | `#6D587C` |

Start with paper and dark ink for the information people need to read. Use a pastel fill to distinguish areas
and its paired ink for a related line or label. Add another hue only when it clarifies a distinction.
Assign hues to suit each figure and keep their meaning consistent within it.

## Scientific objects and software marks

Choose the few strokes that identify both the object and the research action. A clamp jaw meeting a specimen
can explain a constraint more economically than the housing around it. A generic equipment icon can hide that contact.

Temporarily cover the explanatory sentences. Can the reader follow what changes from one step to
the next? Where the action disappears, show the point of contact, a before-and-after state, or a
branch with distinct destinations. Give the drawing enough space to read. Inside each icon,
review clusters of straight segments and hard corners. Redraw eligible contours with smooth
quadratic or cubic strokes; retain facets, mating surfaces and precise angles that identify the object.

For a real software mark, use a reliable reference supplied or identified for the task, or selected
during requested visual calibration. Trace its silhouette, the gaps inside it and its distinguishing features by eye.
Redraw those features with the figure's stroke weight, corner treatment, pen marks and limited fill.
If a reliable reference is unavailable, say so and use a neutral symbol with the software's real name.
In a row, match the apparent weight at display size. An open mark may need more area than a solid one.
Once the mark is recognizable, stop adding detail.

## Three editing decisions

- **Discovery card.** In a small panel about why a response deserved investigation, a formula and fit plot crowded out the anomaly.
  Removing both made room for the comparison curves and the unusual branch. In a figure reporting the fit, keep the fit and its evidence.
- **Frame edge.** An exaggerated bow made the card look bent. Flattening the long edges and leaving a slight overrun at a few joins
  kept the shape steady while preserving the trace of the pen lift.
- **Software icon.** Realistic shading made one mark dominate a row. Keeping its recognizable silhouette and redrawing it
  with the same pen and ink weight as its peers restored the balance.
