# Building an editable Elementor page

**English** · [Português (Brasil)](skills/elementor-native/SKILL.md) · [Home](README.en.md) · [Catalog](CATALOG.en.md)

## Choose the editing method

Identify the document, publication status, template, theme kit and editor version. Inspect a representative page on the same site. Distinguish the page body from site-wide headers, footers, navigation and global styles. Keep a restorable export before replacing existing work.

| Available connection | Recommended approach |
|---|---|
| MCP with widget catalog | Inspect the schema for each type. Create a draft block, save and read its controls back. |
| Atomic composition | Check active capabilities and property types. Use IDs returned by the server. |
| Classic editor with limited MCP support | Use a compatible template import or authorized document API. Preserve the site's feature flags. |
| Offline project | Deliver an importable template and an audit report. Flag checks that require the live editor. |

Before writing, compare the current revision with the starting copy. Reconcile concurrent edits. Keep credentials in the connector or its secret store.

## Map content to controls

| Content | Suggested controls | Editing test |
|---|---|---|
| Two-column hero | Flex container and two children | Set gaps, width and mobile order |
| Title and copy | Heading and Text Editor | Edit the text, H1 tag and typography |
| Photo, logo or product | One Image per attachment | Replace an asset through the Media Library |
| Call to action | Button | Change the label, icon, link and focus style |
| Metrics | Counter or Heading with a caption | Change the value and number format |
| FAQ | Nested Accordion when supported | Edit an answer and test keyboard navigation |
| Shared blocks | Template or supported component | Check whether changes propagate to other instances |
| Dynamic data | Dynamic tags or loops | Test two different records |

Name each layer. Use the kit's styles where appropriate and local widget controls for per-element changes. Keep structural content out of HTML widgets. If a custom interaction needs a dedicated component, define its editable fields and dependencies first.

## Verify the result

1. In a draft, change a heading, replace a photo and change a link. Save, reload, check the public rendering where authorized and restore the test values.
2. Run the [local audit](README.en.md#audit-an-export). Review HTML, shortcodes and styles that could interfere with the visual controls.
3. Test scrolling down and back up at matching positions. Preserve visibility in the editor, in print and with reduced motion. Scope any supplemental animation code to the relevant section.
4. Check mobile, tablet and desktop layouts, zoom, keyboard navigation, sticky header offsets and image loading. Avoid submitting production forms during tests.
5. Review headings, alternative text, canonical URL, structured data and SEO metadata. Avoid duplicating plugin output.
6. Publish only within the authorized scope. Verify the public page without an editor session. Report any checks that still need access.
