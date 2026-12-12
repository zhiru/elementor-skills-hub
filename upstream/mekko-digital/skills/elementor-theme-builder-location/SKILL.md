---
name: elementor-theme-builder-location
description: Register a custom Elementor Pro Theme Builder location (custom header/footer hook, before-content slot, sidebar, after-loop area). Use when the user wants to expose a new theme location that templates can be assigned to in Theme Builder.
---

# elementor-theme-builder-location

Pro-only. Source: `elementor-pro/modules/theme-builder/classes/locations-manager.php`.

Core locations (already registered, do not re-add): exactly four — `header`, `footer`, `archive`, `single`. See `set_core_locations()` at line 585+. `single-post`, `single-page`, `search-results`, `error-404` are document/condition *types*, not locations — `register_core_location()` on them `wp_die()`s, and `register_location('search-results', …)` is a legitimately new location, not a duplicate.

## Register

Hook `elementor/theme/register_locations` (fired once per request from `register_locations()` line 139-155).

```php
add_action( 'elementor/theme/register_locations', function( $manager ) {
    $manager->register_location( 'before_content', [
        'label'           => __( 'Before Content', 'td' ),
        'multiple'        => false,                       // allow multiple templates?
        'public'          => true,                        // shown in UI condition picker?
        'edit_in_content' => true,                        // inline-editable in preview?
        'hook'            => 'my_theme/before_content',   // the action your theme calls
        'remove_hooks'    => [],                          // [ 'callback_name', ... ] removed once a template renders
    ] );
} );
```

Defaults (lines 532-552): `multiple=false`, `public=true`, `edit_in_content=true`, `hook='elementor/theme/' . $location`. To override a core location use `register_core_location( $name, $args )` — it merges into the existing core entry.

## Trigger output

Your theme/plugin fires the `hook` action; the manager attaches at priority 5 and calls `do_location()`. `remove_hooks` callbacks are stripped from the same hook after a template renders (use case: suppress default theme markup once Elementor takes over).

```php
do_action( 'my_theme/before_content' );
```

## Conditions UI

Once registered with `public=true`, the location appears in the Theme Builder "Display Conditions" picker. Conditions logic: `elementor-pro/modules/theme-builder/classes/conditions-manager.php`. A template binds to your location through these conditions (the same surface MCP `create-theme-template` / `set-template-conditions` drive). To register the location on a live site and assert it via `get_locations_manager()->get_locations()`, use `elementor-deploy-verify`.

## Gotchas

- Hook timing: `elementor/theme/register_locations` fires inside `template_redirect` (line 34). Register on `init` or later — too early and the manager isn't ready.
- `multiple=true` lets several templates print at the same location (loop items, repeating slots). Default is single.
- `edit_in_content=false` for locations that don't live inside `the_content` (sidebar, before-content) — otherwise inline editing breaks.
- Don't forget to actually `do_action()` the hook in your theme; registration alone renders nothing.
