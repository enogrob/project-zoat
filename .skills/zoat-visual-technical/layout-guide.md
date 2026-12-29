# Technical document layout guide

## Output and visual language

Default to PDF for technical documents. Honor an explicit alternative format.
Use one concept per page where practical. Each page has a central infographic
that explains its own text. Establish a shared visual vocabulary before drawing
pages. Reuse shapes, line styles, colors and labels for the same components;
show how a concept connects to the preceding and following pages. Include a
legend when symbols need explanation. Use color redundantly with labels.

## Design

Use a restrained technical field-guide aesthetic. The supplied reference informs
these general design conventions. Create original diagrams and layouts for the
new subject and do not copy reference text or illustrations.

| Element | Default treatment |
| --- | --- |
| Page | A4 portrait, generous margins around 22 mm, white background |
| Running header | Short document title left, series or section label right, thin double rule below |
| Section title | Large readable serif heading, numbered when useful |
| Body | Readable sans serif, approximately 10–11 pt in print |
| Figures | Thin bordered panels, clear labels, captions and meaningful arrows |
| Illustration | Original pen-and-ink line drawings or clean technical vectors |
| Explanations | One or two columns, with a clear reading order |
| Procedure | Numbered steps with short bold labels and supporting text |
| Footer | Fine rule and page number |

These are defaults, not fixed requirements. Adapt to the content and requested
medium. Use a single column when narrow columns compromise legibility.

## Profiles

| Profile | Treatment |
| --- | --- |
| `:monochrome` | Black text, white background, black line work and optional gray shading. Differentiate elements through labels, line styles and shapes. |
| `:color` | Retain the monochrome typography and rules. Add restrained pastel fills to illustrations and diagram panels, such as pale blue, mint, lavender or warm cream. Use dark outlines and labels. |

Color must carry no meaning that is unavailable in labels or shapes. Check a
grayscale rendition and avoid pale text on pale backgrounds. Keep body text
black on white. Do not apply a full-page color wash by default.

## Page composition

1. Establish the running header and a descriptive section heading.
2. Give the concept a central infographic showing its relationships or process.
   Use illustrations as explanations and connect their labels to the text below.
3. Use original line illustrations to clarify structure or mechanism. Explain
   what each arrow or connection means.
4. Follow with concise explanatory paragraphs and a numbered protocol when
   the subject calls for actions.
5. Add a caption or takeaway and a source reference where needed.
6. Break across pages before reducing type to fit. Keep captions with figures.

## Example requests

```ruby
apply_skill :zoat_visual_technical, from: :project_zoat

create :technical_document,
  topic: :rails_request_lifecycle,
  format: :pdf
```

```ruby
apply_skill :zoat_visual_technical,
  from: :project_zoat,
  visual_profile: :color

create :technical_document,
  source: :provided_notes,
  format: :pdf
```

These examples describe intent for an LLM host. They do not invoke a Ruby
runtime or guarantee a PDF renderer.

## Review

Check the actual rendered pages at reading size. Compare adjacent pages for
consistent symbol meanings and palette. Verify that every central figure explains
its page's concept and that the sequence is coherent. Verify text and figure labels
against the supplied sources, diagram relationships, hierarchy, alignment,
margins, page breaks and contrast. For color, inspect pastel fills and grayscale
legibility. Check that text is selectable where the renderer supports it.
Record any checks that could not be performed. A design brief alone does not
establish that a document was rendered or reviewed.
