# zoat-visual-rich v1.0.0

A portable **AI authoring skill** + a small dependency-free **Jekyll visual component library**. Complements existing `zoat-visual-text`, `zoat-visual-mermaid` and `zoat-visual-blog`.

## Installation into a Jekyll blog
Copy from `jekyll/` into your Jekyll project's equivalent folders:

- `jekyll/_includes/visual-*.html` → `_includes/`
- `jekyll/assets/css/rich-visual.css` → `assets/css/`
- `jekyll/assets/js/rich-visual.js` → `assets/js/`

Add to your layout (`_layouts/post.html` or site default layout), inside `<head>`:

```liquid
<link rel="stylesheet" href="{{ '/assets/css/rich-visual.css' | relative_url }}">
```

Add before closing `</body>`:

```liquid
<script src="{{ '/assets/js/rich-visual.js' | relative_url }}" defer></script>
```

For each post, declare concept arrays in YAML front matter (see `examples/demo-data.yml`) and include the components:

```liquid
{% include visual-grid.html title="Core concepts" items=page.concepts %}
{% include visual-perspectives.html id="semantic-views" title="Different views" items=page.perspectives %}
{% include visual-timeline.html title="Inquiry path" items=page.timeline %}
```

`id` for each perspective switcher **must be unique per page**. The interactive switcher requires JS, but its entire content remains visible when JS is off. Never assume percent completion without evidence.

## Usage prompt
> Apply `zoat-visual-rich` to the article and use the minimum useful number of components. Combine it with `zoat-visual-text` and `zoat-visual-mermaid`; do not alter the semantics of the latter. Give me a Jekyll-ready package with the article, templates, CSS and JS.

## Editorial principles
- Explanation precedes illustration.
- Avoid decoration-only cards and badges.
- Do not present conceptual descriptions as measured implementation.
- Use SVG for custom layouts and Mermaid for actual relationship/process diagrams.
- Prefer static renderable HTML and progressively enhance JS.
- Check keyboard accessibility, mobile layout and build output.

## Local check
```bash
bundle exec jekyll build
```

This package is a **template** and has not been integrated into an existing repository. Review local theme CSS to avoid conflicts. No third-party JS/CSS dependency is required.
