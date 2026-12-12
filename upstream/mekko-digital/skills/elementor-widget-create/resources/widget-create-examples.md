# Widget-create examples and deeper patterns

Read this only when scaffolding a non-trivial widget. Reference files in `elementor-free/` and `elementor-pro/`; do not inline their code in the SKILL.

## Control types reference

`Elementor\Controls_Manager::*` — see `elementor-free/elementor/includes/managers/controls.php`. Common: TEXT, TEXTAREA, NUMBER, SWITCHER, SELECT, SELECT2, CHOOSE, COLOR, MEDIA, ICONS, GALLERY, REPEATER, WYSIWYG, CODE, URL, HIDDEN, RAW_HTML, BUTTON, DIVIDER, HEADING, TABS, DATE_TIME.

Responsive controls: `add_responsive_control()`. Group controls (typography/border/background/box-shadow/text-shadow/css-filter/image-size/flex-container/flex-item): `add_group_control()`. Group constants in `Elementor\Group_Control_*`.

Conditional display:
- `'condition' => [ 'other_control' => 'value' ]` — AND match (any of value array OK).
- `'conditions'` — nested AND/OR (`{ relation: 'or', terms: [...] }`). Both `condition`/`conditions` are control args evaluated in the editor (client-side) to show/hide controls; there is no `check_conditions()` on `Controls_Stack`.

Dynamic tags on a control: `'dynamic' => [ 'active' => true, 'categories' => [ TagsModule::TEXT_CATEGORY ] ]`.

## Skins (classic only)

Skin = swappable render layer. Extend `Elementor\Skin_Base`, override `get_id()`, `get_title()`, `render()`. Register inside `_register_skins()` of the widget:

```php
$this->add_skin( new \My_Plugin\Skins\Skin_Cards( $this ) );
```

Posts widget (`elementor-pro/modules/posts/widgets/posts.php`) is the canonical example.

## Repeater control

```php
$repeater = new \Elementor\Repeater();
$repeater->add_control( 'item_text', [ 'type' => Controls_Manager::TEXT ] );
$this->add_control( 'list', [
    'type' => Controls_Manager::REPEATER,
    'fields' => $repeater->get_controls(),
    'title_field' => '{{{ item_text }}}',
] );
```

In `render()`: `foreach ( $settings['list'] as $item )`. In `content_template()`: `<# _.each( settings.list, function( item ) { #> ... <# } ); #>`.

## Pro Posts_Base pattern

`elementor-pro/modules/posts/widgets/posts-base.php` provides:
- query controls (`register_query_section`)
- pagination controls
- query filter hook `elementor/query/{query_id}` for custom WP_Query manipulation

Override `query_posts()` only if you need a non-WP_Query data source.

## Pro Carousel_Base pattern

`elementor-pro/modules/carousel/widgets/base.php` configures Swiper. Override `add_repeater_controls()` and `render_slide()`.

## Atomic Prop_Type cheatsheet

Files in `elementor-free/elementor/modules/atomic-widgets/PropTypes/`:
- `String_Prop_Type`, `Number_Prop_Type`, `Boolean_Prop_Type`
- `Link_Prop_Type`, `Image_Prop_Type`, `Image_Src_Prop_Type`
- `Color_Prop_Type`, `Size_Prop_Type`, `Dimensions_Prop_Type`, `Border_Width_Prop_Type`
- `Classes_Prop_Type`, `Attributes_Prop_Type`
- `Html_V3_Prop_Type` (rich text tree), `Repeatable_Prop_Type`
- `Background_Prop_Type`, `Filter_Prop_Type`, `Transform_Prop_Type`
- `Overridable_Prop_Type` (from `modules/components/PropTypes/`) for component-instance overrides

Default value: `Prop_Type::make()->default( $value )`. Required: `->required()`. Description (for editor tooltip): `->description( '...' )`.

## Atomic styles + twig

Style definitions (`Style_Definition`, `Style_Variant`) live next to the widget. Twig template gets `props` and `id`. Renderer: `modules/atomic-widgets/elements/base/has-element-template.php`.

If you need server-side render instead of twig, override `render()` and DO NOT use `Has_Template` trait.

## Pro license-gated registration

Pro modules wrap `Widgets_Manager::register()` in `API::is_licence_has_feature( 'feature-name', ... )`. Example in `elementor-pro/modules/dynamic-tags/module.php:43-53`. Custom Pro-style widgets do not need this; only the core team's license checks do.
