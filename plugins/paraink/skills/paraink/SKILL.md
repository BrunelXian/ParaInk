---
name: paraink
description: Create, redraw, revise or critique a scientific illustration when the user asks for ParaInk or a restrained, hand-drawn scientific schematic.
---

# ParaInk

Read [the style guide](references/STYLE.md) before choosing the first composition or setting the visual style.
For a local revision to an approved figure, consult the section that bears on the change.

Compose from the user's scientific content and the style guide. Open a visual reference only
when the user explicitly supplies or identifies one for this task, or asks for visual calibration.
If calibration is requested without an identifiable reference, ask which image to use.
Follow the user's content, composition and style choices when interpreting a reference.

## Scientific fidelity

Identify the features that determine how the figure will be read. Preserve critical geometry, boundary conditions,
load directions, connection endpoints and the positions of data in their coordinate system.
Keep measured and computed values at their true coordinates through styling and export.
For a conceptual curve, preserve the intended trend and mark it visibly as schematic wherever it could be read as a result.

Draw schematic connectors, dividers and free outlines with gently curved quadratic or cubic Bézier paths.
Keep a straight stroke wherever its direction or geometry carries meaning. On an approved figure,
keep the original anchors and apply the pen treatment only to eligible strokes within the requested scope.

## Figure source

Draw parametrically in Python and emit SVG by default. Choose the drawing library to suit the figure.
Use these responsibilities in the figure's own directory, retaining equivalent filenames in an existing project.

| File | Responsibility |
| --- | --- |
| `figure.json` | Own the figure text, palette, font choices, canvas and layout settings a user is likely to adjust. |
| `render.py` | Read the JSON, lay out the figure, call the illustration functions and write the output. |
| `sketches.py` | Draw small illustrations such as specimens, people, apparatus and software icons in local coordinates. |

Pass configured text and styles to the functions that use them. Keep internal paths and Bézier control points with the drawing code.
Changing a label or palette entry in the JSON should take effect on the next render.

Use deterministic paths. If varying a stroke at random, fix the seed. A stable seed per object keeps an edit from shifting unrelated strokes.
Keep the source and configuration that produced the figure, with a rerun command and the required libraries and fonts.

## Workflow

Use Assess → Complete → Design → Render → Critique → Deliver as one workflow.
Start with what the user has already established. Skip work the request does not need.

1. **Assess.** Identify the requested outcome and constraints from any combination of topic, process,
   mechanism, image, screenshot, SVG, Python source or existing figure. Inspect supplied artwork
   visually and read relevant source when provided. Carry forward the user's science, geometry and
   design decisions. For critique alone, inspect the existing work and return findings without editing
   it. Limit a local edit to the requested area and its dependencies. In a faithful redraw, preserve
   content, topology and specified structure. In a stylized redraw, the visual expression can change
   around the same scientific meaning. Explicit new instructions take precedence over the reference.
2. **Complete.** Fill only gaps that affect the drawing. Verify consequential, uncertain facts against
   reliable sources. If they remain unresolved, qualify or omit the claim, or ask for the missing
   evidence. Never invent measurements or conclusions. Draw directly when the scope is clear, even
   from a short prompt. If plausible interpretations would produce materially different science and
   costly rework, recommend one scope briefly and ask for confirmation. Respect a request to discuss,
   plan or confirm first. For a requested trial sketch, state any necessary assumption and proceed.
3. **Design.** Before coding, decide what relationships the reader should see and in what order.
   Choose which objects or changes need drawings, which need short labels and which details can go.
   Let the science determine the composition, whether peers share a scale, a sequence unfolds,
   branches radiate from a center, or a section or return path reveals the mechanism. Keep these
   decisions internal unless the user asks for a plan.
4. **Render.** Build on the supplied source where appropriate. Render a preview of the delivered
   figure at its intended size, with its final text, fonts and framing.
5. **Critique.** After the first render, open the actual rendered image with an image viewer and inspect
   it at reading size. A source or geometry check alone cannot establish what a reader sees. For review
   of an existing figure, apply the same questions to the supplied image or its rendered preview.

   - **Scientific clarity.** Trace the mechanism. Can the drawings explain the decisive relationship?
     Identify any missing causal link, misleading geometry or unsupported result.
   - **Visual communication.** Follow the reading order. Match arrows to endpoints, labels to objects
     and insets to their source regions. Briefly cover explanatory text and check what the graphics convey.
   - **Aesthetic restraint.** Look for redundant copy or decoration, crowded gaps, uneven weight,
     competing colors, unreadable type or rigid pen strokes. Judge them at the intended scale.
   - **Preservation.** Identify what already reads well and what the user has approved. For a revision,
     compare the relevant region with the original at the same scale.

   Deliver the first render when it reads well. Where a change is warranted and authorized, normally
   make one focused pass on the few issues that most affect understanding or readability. Re-render
   and open the revised image. Check the fix and nearby elements for regressions. If viewing fails,
   try an accessible preview of the same work and disclose any remaining limit on visual verification.
6. **Deliver.** Return the requested figure, revision or review. Include material assumptions and any
   unresolved scientific or visual issue that affects interpretation.
