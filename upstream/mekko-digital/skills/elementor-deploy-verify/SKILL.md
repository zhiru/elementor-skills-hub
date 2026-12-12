---
name: elementor-deploy-verify
description: Deploy a custom Elementor extension (widget, dynamic tag, form action, theme location) to a staging WordPress site via wp-cli or an MCP runtime, then verify it registered and renders. Use to install and test scaffolded code on a real site.
---

# elementor-deploy-verify

Takes scaffolded Elementor PHP (from `elementor-widget-create`, `elementor-dynamic-tag`, `elementor-form-action`, `elementor-theme-builder-location`) and proves it works on a live/staging site. Loop: **place file → load → assert registered → render-check → flush CSS**.

**Safety: staging/local only.** Never deploy unverified code to production. Confirm the target is non-prod before writing files or activating plugins.

## 1. Pick a runtime

Detect what's available, in order of preference:

- **MCP runtime present** (Novamira, or any MCP exposing wp-cli/file tools): use its file-write + run-wp-cli + eval-php tools. Richest path; preferred when connected.
- **wp-cli reachable** (shell on the host, or `docker exec <container>` for a containerized site): the baseline. All snippets below assume this.
- **Neither**: emit the file contents + the exact commands for the user to run, and stop. Do not guess at a runtime.

For the exact command forms (wp-cli, `docker exec`, Novamira mapping) and Elementor's native CLI surface, Read `resources/wp-cli-reference.md`.

## 2. Place the file

- **Single-file extension** → drop in `wp-content/mu-plugins/<slug>.php` (auto-loads, no activation needed). Fastest for one widget/tag/action.
- **Multi-file / real plugin** → `wp-content/plugins/<slug>/` then `wp plugin activate <slug>`.

Get the file onto the WP filesystem with the runtime's file tool, or `docker cp ./<slug> <container>:/var/www/html/wp-content/plugins/`.

## 3. Assert it registered

Run the type-specific `wp eval` assertion — full proven snippets in `resources/verify-snippets.md`. One-liners:

- **Widget**: `\Elementor\Plugin::instance()->widgets_manager->get_widget_types('NAME')` → non-null.
- **Dynamic tag**: `\Elementor\Plugin::instance()->dynamic_tags->get_tag_info('NAME')` → non-null.
- **Pro form action**: `\ElementorPro\Modules\Forms\Module::instance()->actions_registrar->get('NAME')` → non-null.
- **Pro theme location**: `\ElementorPro\Modules\ThemeBuilder\Module::instance()->get_locations_manager()->get_locations()` → key present.

If MISSING: the registration hook didn't fire (wrong hook, plugin not active, fatal on load — check `wp plugin list` and PHP error log).

## 4. Render-check (widgets/tags)

Confirms `render()` doesn't fatal and actually outputs — catches the "blank frontend" class. Build a throwaway draft page with `_elementor_data` containing the element, render headlessly via `frontend->get_builder_content_for_display($pid)`, grep for a marker, delete the page. Full snippet in `resources/verify-snippets.md`. If render fails, hand off to `elementor-debug-render`.

## 5. Flush

`wp elementor flush-css` after any control/style change; `wp cache flush` if object cache is on. Atomic 4.0 prop-schema changes may also need the page re-saved.
