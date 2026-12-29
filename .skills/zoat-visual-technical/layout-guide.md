# Technical field-guide visual language

## Reference conventions

Inspect supplied pages as visual evidence. The illustrated field-guide pattern
uses a running header with fine rules, a prominent serif concept title, a
central explanatory figure with its own heading and caption, then compact
explanation and a numbered protocol. A cover or introduction may instead show
the whole subject and a contents list. Adapt these conventions to the source
and audience. Create original illustrations for the new subject.

## Page structure

| Area | Default treatment |
| --- | --- |
| Format | PDF, A4 portrait, white paper and approximately 20–22 mm margins |
| Header | Short series title on the left, section label on the right, fine rule |
| Title | Large serif concept title, optionally numbered, with a short subtitle |
| Figure | Dominant central infographic, labeled elements and a concise caption |
| Text | Two columns where legible, readable 10–11 pt body text |
| Protocol | Numbered steps with short bold action labels when appropriate |
| Footer | Fine rule and page number, source notes where needed |

Allow figures and text to determine their space. Break across pages before
shrinking text. Use a single column if the content needs more width.

## Shared visual vocabulary

1. Identify recurring concepts and assign each a stable shape, line treatment
   and optional color. Label the mapping in a compact legend when useful.
2. Make the figure explain the page's specific claim, sequence, comparison or
   mechanism. Connect its labels to the prose and identify what arrows mean.
3. Reuse symbols with the same meanings on later pages. Vary figure topology
   and scale as the concept changes. Connect successive concepts through the
   narrative and recurring symbols.
4. Use fine outlines, selective hatching, subtle depth or clean technical
   vectors where they clarify structure. Use original drawings. Diagram boxes
   alone may be insufficient when the mechanism needs an illustration.
5. Keep all meaning legible without color. Choose the drawing method according
   to available tools and the explanatory need. Direct PDF vectors, SVG and
   original illustrations are all suitable when they meet the visual contract.

## Profiles

| Profile | Treatment |
| --- | --- |
| `:monochrome` | Black text and outlines on white, with optional gray shading |
| `:color` | Black typography and rules, restrained pastel fills for illustration elements |

Use dark labels and outlines in both profiles. Check grayscale legibility.
Avoid full-page color washes by default.

## Example

```ruby
apply_skill :zoat_visual_technical,
  from: :project_zoat,
  visual_profile: :color

explain :understanding, as: :technical_document
```

PDF is the default. An explicit `format: :pdf` is also valid. The notation
requests a workflow from the host and does not run a Ruby program.

## Review

Inspect each rendered page at reading size and compare adjacent pages.
Verify title hierarchy, meaningful illustrations, consistent symbols, correct
labels and arrows, source fidelity, margins and page breaks. Check the
relationship between each figure and its text. Confirm selectable text when
supported. Report checks that could not be performed.
