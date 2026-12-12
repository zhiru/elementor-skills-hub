# Verify snippets

Copy-paste `wp eval` assertions. Run inside the WP root. For a containerized site prefix with
`docker exec <container> sh -c 'cd /var/www/html && ... --allow-root'`. Replace `NAME` with the
extension's `get_name()`. Each prints a one-word verdict so the result is greppable.

All widget/tag/render snippets below were validated against Elementor free 4.1.1 (WP 6.9, PHP 8.3,
wp-cli 2.12). Pro snippets are written against Elementor Pro source; confirm once Pro is active.

`NAME` must be a bare slug (`[a-z0-9_-]+`) — it's interpolated into the PHP string literals below,
so a value containing `"` or `$` would break the eval. Elementor `get_name()` slugs already satisfy
this; if yours doesn't, fix the slug rather than the snippet.

## Widget registered

```php
wp eval '
$w = \Elementor\Plugin::instance()->widgets_manager->get_widget_types("NAME");
echo $w ? "REGISTERED title=".$w->get_title().PHP_EOL : "MISSING".PHP_EOL;
' --allow-root
```

`get_widget_types('NAME')` triggers widget init, so the `elementor/widgets/register` hook fires even
in CLI context — no need to bootstrap the frontend.

## Dynamic tag registered

```php
wp eval '
$info = \Elementor\Plugin::instance()->dynamic_tags->get_tag_info("NAME");
echo $info ? "REGISTERED class=".$info["class"].PHP_EOL : "MISSING".PHP_EOL;
' --allow-root
```

To list every registered tag name: `array_keys( \Elementor\Plugin::instance()->dynamic_tags->get_tags_config() )`.

## Render-check (widget or tag-backed widget)

Proves `render()` runs and outputs. Builds a throwaway draft, renders headlessly, cleans up.

```php
wp eval '
$data = [[
  "id" => "a1b2c3d", "elType" => "container", "elements" => [[
    "id" => "d4e5f6g", "elType" => "widget", "widgetType" => "NAME",
    "settings" => [ /* required settings, e.g. "title" => "MARK_OK" */ ],
  ]],
]];
$pid = wp_insert_post([ "post_title"=>"verify", "post_status"=>"draft", "post_type"=>"page" ]);
if ( ! $pid || is_wp_error($pid) ) { echo "INSERT_FAIL".PHP_EOL; return; }
update_post_meta($pid, "_elementor_edit_mode", "builder");
update_post_meta($pid, "_elementor_data", wp_slash(json_encode($data)));
\Elementor\Plugin::instance()->files_manager->clear_cache();
$html = \Elementor\Plugin::instance()->frontend->get_builder_content_for_display($pid);
echo ( strpos($html, "MARK_OK") !== false ) ? "RENDER_OK len=".strlen($html).PHP_EOL : "RENDER_FAIL".PHP_EOL;
wp_delete_post($pid, true);
' --allow-root
```

Swap `MARK_OK` for a string your widget is guaranteed to output given the settings you pass. A
`RENDER_FAIL` with non-trivial `len` usually means the widget rendered but the marker text differs;
`len=0` or a PHP fatal in the log means `render()` itself broke → use `elementor-debug-render`.

## Pro: form action registered

Use the non-deprecated registrar accessor — `get_form_actions()` is deprecated since 3.5.0
(`elementor-pro/modules/forms/module.php:169`). The `actions_registrar` property is public; its
`get()` returns the instance for a name, or the full keyed array with no arg
(`elementor-pro/core/utils/registrar.php:61`).

```php
wp eval '
$reg = \ElementorPro\Modules\Forms\Module::instance()->actions_registrar;
$a = $reg->get("NAME");
echo $a ? "REGISTERED".PHP_EOL : "MISSING (have: ".implode(",", array_keys($reg->get())).")".PHP_EOL;
' --allow-root
```

Custom actions must register on `elementor_pro/forms/actions/register` (not the deprecated
`add_form_action()` path). See `elementor-form-action`.

## Pro: theme-builder location registered

Source: `elementor-pro/modules/theme-builder/classes/locations-manager.php:492` (`get_locations`).
`get_locations()` self-triggers `register_locations()`, so the `elementor/theme/register_locations`
hook fires in CLI context.

```php
wp eval '
$locs = \ElementorPro\Modules\ThemeBuilder\Module::instance()->get_locations_manager()->get_locations();
echo isset($locs["NAME"]) ? "REGISTERED".PHP_EOL : "MISSING (have: ".implode(",", array_keys($locs)).")".PHP_EOL;
' --allow-root
```

## Listing the live widget inventory (feature-lookup cross-check)

```php
wp eval 'echo implode("\n", array_keys(\Elementor\Plugin::instance()->widgets_manager->get_widget_types()));' --allow-root
```

Use this to confirm what's actually registered on a given install (free vs Pro, atomic experiment
on/off) rather than relying on the static matrix alone.
