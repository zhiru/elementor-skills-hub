---
name: elementor-design-to-page
description: Convert a design — image, Figma, HTML, or text spec — into a real Elementor page by planning the layout, placing widgets, building the _elementor_data, and deploy + render-verifying via an MCP or wp-cli. Use to turn a mockup or spec into an Elementor page.
---

# elementor-design-to-page

Turn a design into a working Elementor page. This is the **page-building** workflow that ties the other Elementor skills together — it places and arranges *existing* widgets into a layout, and only authors new code when a needed widget doesn't exist.

This skill orchestrates a process; it does not duplicate the others. Hand off to them at the marked steps.

## Step 0 — pick the build runtime

- **MCP page-builder connected** (elementor-mcp, Novamira, …): use its tools (`create-page`, `add-container`, `add-widget`, `build-page`, `set-dynamic-tag`). Preferred — it validates settings for you.
- **Otherwise**: build the `_elementor_data` JSON yourself and write it over wp-cli. Schema + the settings-key discovery method are in `resources/page-build-reference.md`. For the wp-cli/Docker/Novamira transport, see `elementor-deploy-verify`'s `resources/wp-cli-reference.md`.

## Step 1 — read the design → layout plan

Accept any input: image/screenshot (read it visually), Figma (link or exported CSS/JSON), HTML/CSS (most deterministic), or a text spec. Produce a **section tree** before touching the site:

- Top-level **sections** → Elementor **containers** (flex). Note for each: direction (row/column), content width (boxed/full), gap, alignment, background.
- Inside each, the **blocks** → widgets (heading, text-editor, image, button, icon-list, …) or nested containers for columns.
- Capture responsive intent (stack on mobile?) and any repeated/looped content.

State the plan to the user before building.

## Step 2 — map blocks to widgets (free vs Pro vs custom)

For each block, decide the widget:

1. Is it a stock widget? Use **`elementor-feature-lookup`** to confirm free vs Pro (and that it exists on this install — Pro/experiments gate some).
2. If the design needs something no stock widget covers → scaffold it with **`elementor-widget-create`**, then install + confirm with **`elementor-deploy-verify`** *before* you place it in the page.
3. Prefer free widgets unless the design genuinely needs a Pro one; flag Pro dependencies to the user.

## Step 3 — build the page

- **MCP path**: `create-page` → per section `add-container` → `add-widget` into it → set settings. Use `get-widget-schema` to learn each widget's settings.
- **wp-cli path**: assemble the `_elementor_data` element tree (skeleton + per-widget settings) and write it to the page's post meta. Get exact setting keys by **introspecting the live widget** (`get_widget_types('name')->get_controls()`) — never guess keys; they differ by version. Full method, tree schema, and a worked hero example are in `resources/page-build-reference.md`.

## Step 4 — verify

- **Renders**: use the render-check in **`elementor-deploy-verify`** (build/save the page, render headlessly, confirm no fatal and the expected markup is present), then `wp elementor flush-css`.
- **Looks right**: screenshot the page URL (use the `playwright-cli` skill) and compare against the source design; iterate on settings.
- If render fails or output is blank/stale → **`elementor-debug-render`**.

## Gotchas

- Responsive values use suffixed keys: `<key>_tablet`, `<key>_mobile` (e.g. `align`, `align_tablet`). Desktop is the bare key.
- Common/advanced per-element keys are underscore-prefixed: `_element_id`, `_css_classes`, `_element_width`, `_margin`, `_padding`.
- Media controls are objects: `image => [ 'id' => <attachment_id>, 'url' => <url> ]`, not a bare URL — sideload the image into the Media Library first (MCP `sideload-image`, or `wp media import`).
- Bind a dynamic value via the `__dynamic__` map on the element settings (see `elementor-dynamic-tag`); MCP exposes this as `set-dynamic-tag`.
- Classic vs atomic 4.0: classic widgets use `widgetType`; atomic elements use `e-*` element types with a typed prop schema. Don't mix settings shapes — check which the design/site targets.
- Every container and widget needs a unique 7-char hex-ish `id`; duplicate ids silently break the tree.
