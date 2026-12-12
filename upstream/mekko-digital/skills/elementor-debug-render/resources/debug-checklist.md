# Elementor render debug — full checklist

Use after the SKILL's 5-bucket triage hasn't isolated the issue.

## Editor-side blank canvas

- [ ] Browser console: any uncaught JS error from `editor.js` / Marionette / React? Note the failing element id.
- [ ] Browser console: `elementor.elements.toJSON()` — does the element appear at all? If missing, `_elementor_data` lost it on load.
- [ ] Network tab: `elementor_ajax` action `save_builder` — last successful save before breakage.
- [ ] Disable other Elementor add-ons one by one (Crocoblock, Essential Addons, Premium Addons, Hello+). Their JS often hooks the editor and dies silently.
- [ ] Switch user role — capability gates (`edit_with_elementor`) can hide things.
- [ ] Inspect the saved JSON: `wp post meta get <id> _elementor_data | jq '.[]'` — look for null `widgetType`, malformed `settings`, or orphaned `elements: []`.

## Editor preview iframe blank

- [ ] `wp-content/debug.log` (with `WP_DEBUG_LOG=true`): preview iframe URL is `/?p=<id>&elementor-preview=<id>&ver=...`. PHP fatals there only show in the log, not the editor UI.
- [ ] Visit the preview URL directly in a new tab. Same error? Frontend render path is the problem.
- [ ] Check `render()` for: missing `$settings['key']` access (use `??`), unguarded `wp_kses_post` on null, foreach over non-array.
- [ ] If the iframe loads but is empty, look for `display:none` from a parent (CSS regression) before blaming PHP.

## Frontend-only broken

- [ ] `_elementor_css` post-meta vs current page settings — out-of-sync means CSS regen needed.
- [ ] Asset registry: `wp post meta get <id> _elementor_page_assets` shows the JS/CSS list locked in at save time. A widget added by code post-save won't enqueue. Re-save the page.
- [ ] Page cache (Cloudflare, WP Rocket, LiteSpeed, hosting cache): purge for that URL.
- [ ] CDN: serve fresh `?ver=` query string — Elementor bumps it on regen, but CDNs sometimes ignore querystrings.
- [ ] CSS-print method: Elementor Settings → Advanced → CSS Print Method. Switch "External File" ↔ "Internal Embedding" to force a rebuild path.
- [ ] Optimized DOM / Improved Asset Loading / Element Caching experiments — toggle off to isolate.

## _elementor_data malformed

- [ ] Backup the meta value before any edit: `wp post meta get <id> _elementor_data > backup.json`.
- [ ] Validate JSON: `jq . backup.json`. If parse fails, the editor will refuse to load.
- [ ] Common causes: UTF-8 BOM injection by a server-side filter, `wp_kses` stripping quotes, an integration plugin double-encoding.
- [ ] Restore from a revision: `wp post revisions list <id>` and `wp post meta update <id> _elementor_data "$(wp post revision get <revision_id> --field=...)"` — Elementor stores its data in revisions too.

## Atomic 4.0 (e-* elements) specific

- [ ] Element type starts with `e-`. If you see `widgetType: "e-button"` but blank render, the props schema rejected the saved value.
- [ ] Validate by loading the page in editor with devtools → React DevTools → find the atomic node → inspect `props`. Compare to `define_props_schema()` in the widget class.
- [ ] Schema mismatch on a transformer: `modules/atomic-widgets/PropsResolver/` — find the transformer for the failing prop type and check its `transform()` return.
- [ ] Missing twig template: `Has_Template` trait expects `<element-type>.html.twig` adjacent to the PHP file. Silent empty render if absent.
- [ ] Atomic CSS: classes generated from `Style_Definition` land in `_elementor_css`. If a class is on the element but the rule isn't in the CSS file, regen.
- [ ] Atomic experiments: Elementor → Settings → Features. Toggles for atomic widgets, container, optimized markup, atomic-form change render path entirely. Note the active experiments before debugging.
- [ ] `e-div-block` / `e-flexbox` containers: their child render uses a different walker (`atomic-widgets/elements/base/`). A child rendering empty often means parent layout collapsed it (zero height/width). Check the inspector for the parent.

## Pro override silently replacing free widget

Several free widgets get hijacked when Pro is active (Posts, Form, Carousel). If the bug only reproduces with Pro, check:
- `elementor-pro/modules/posts/` — Posts widget extends free Posts.
- `elementor-pro/modules/loop-builder/` — Loop Grid/Carousel override Posts behavior.
- `elementor-pro/modules/atomic-form/` — atomic Form replaces the free atomic form when active.

Temporarily deactivate Pro to confirm.

## Filters / hooks that other plugins abuse

Grep your `wp-content/plugins` for these — a third-party plugin returning empty often shows up here:

- `elementor/widget/render_content`
- `elementor/element/before_section_start` / `..._end`
- `elementor/frontend/the_content`
- `elementor/widget/print_template`
- `elementor/document/save/data`
- `elementor/files/css/parse_content_css` (CSS-side surprises)
