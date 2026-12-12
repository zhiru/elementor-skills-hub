# Elementor element + widget matrix (free vs Pro)

Format: `name | tier | module`

Sources:
- Free elements (non-widget): `elementor-free/elementor/includes/elements/*.php`
- Free core widgets: `elementor-free/elementor/includes/widgets/*.php`
- Free modules: `elementor-free/elementor/modules/*/widgets/*.php`
- Free atomic (4.0): `elementor-free/elementor/modules/atomic-widgets/elements/*/`
- Pro: `elementor-pro/elementor-pro/modules/*/widgets/*.php`

Registration hooks: widgets → `elementor/widgets/register`; elements → `register_element_type()` on the Elements Manager (`includes/managers/elements.php:162`; `elements_registered` action @281, `categories_registered` @386; atomic elements `atomic-widgets/module.php:279-291`).

## Free — elements (containers, not widgets)

section | free | core (legacy row-style section)
column | free | core (legacy column inside section)
container | free | core (flexbox/grid container, classic editor)
repeater | free | core (internal; used by widgets with sub-items)
e-div-block | free | atomic-widgets
e-flexbox | free | atomic-widgets
e-tabs | free | atomic-widgets
e-tabs-menu | free | atomic-widgets
e-tab | free | atomic-widgets
e-tabs-content-area | free | atomic-widgets
e-tab-content | free | atomic-widgets
e-form | free+pro gate | atomic-widgets (requires Pro active + experiment `e_pro_atomic_form`)
e-form-success-message | free+pro gate | atomic-widgets (same gate)
e-form-error-message | free+pro gate | atomic-widgets (same gate)

## Free — core (includes/widgets)

accordion | free | core
alert | free | core
audio | free | core
button | free | core
common | free | core (internal base, not user-facing)
counter | free | core
divider | free | core
google_maps | free | core
heading | free | core
html | free | core
icon | free | core
icon-box | free | core
icon-list | free | core
image | free | core
image-box | free | core
image-carousel | free | core
image-gallery | free | core
inner-section | free | core (legacy section)
menu-anchor | free | core
progress | free | core
rating | free | core
read-more | free | core (theme-builder helper)
shortcode | free | core
sidebar | free | core
social-icons | free | core
spacer | free | core
star-rating | free | core
tabs | free | core
testimonial | free | core
text-editor | free | core
toggle | free | core
video | free | core
wp-widget-* | free | core (WordPress widget bridge)

## Free — modules

contact-buttons | free | floating-buttons
floating-bars-var-1 | free | floating-buttons
link-in-bio | free | link-in-bio
nested-accordion | free | nested-accordion
nested-tabs | free | nested-tabs
text-path | free | shapes

## Free — atomic 4.0 (Elementor 4.x editor)

e-button | free | atomic-widgets
e-divider | free | atomic-widgets
e-heading | free | atomic-widgets
e-image | free | atomic-widgets
e-paragraph | free | atomic-widgets
e-self-hosted-video | free | atomic-widgets
e-svg | free | atomic-widgets
e-youtube | free | atomic-widgets
(Container/flexbox/tabs/form atomic types are elements, listed in the Elements section above — not widgets.)

## Pro

animated-headline | pro | animated-headline
blockquote | pro | blockquote
call-to-action | pro | call-to-action
media-carousel | pro | carousel
reviews | pro | carousel
testimonial-carousel | pro | carousel
code-highlight | pro | code-highlight
countdown | pro | countdown
flip-box | pro | flip-box
contact-buttons-var-1 | pro | floating-buttons
contact-buttons-var-3 | pro | floating-buttons
contact-buttons-var-4 | pro | floating-buttons
contact-buttons-var-5 | pro | floating-buttons
contact-buttons-var-6 | pro | floating-buttons
contact-buttons-var-7 | pro | floating-buttons
contact-buttons-var-8 | pro | floating-buttons
contact-buttons-var-9 | pro | floating-buttons
contact-buttons-var-10 | pro | floating-buttons
floating-bars-var-2 | pro | floating-buttons
floating-bars-var-3 | pro | floating-buttons
(contact-buttons-var-2 is absent in source)
form | pro | forms
login | pro | forms
gallery | pro | gallery
global | pro | global-widget
hotspot | pro | hotspot
template | pro | library
link-in-bio-var-2 | pro | link-in-bio
link-in-bio-var-3 | pro | link-in-bio
link-in-bio-var-4 | pro | link-in-bio
link-in-bio-var-5 | pro | link-in-bio
link-in-bio-var-6 | pro | link-in-bio
link-in-bio-var-7 | pro | link-in-bio
loop-carousel | pro | loop-builder
loop-grid | pro | loop-builder
taxonomy-filter | pro | loop-filter
lottie | pro | lottie
mega-menu | pro | mega-menu
nav-menu | pro | nav-menu
nested-carousel | pro | nested-carousel
off-canvas | pro | off-canvas
paypal-button | pro | payments
stripe-button | pro | payments
portfolio | pro | posts
posts | pro | posts
price-list | pro | pricing
price-table | pro | pricing
progress-tracker | pro | progress-tracker
search | pro | search
share-buttons | pro | share-buttons
slides | pro | slides
facebook-button | pro | social
facebook-comments | pro | social
facebook-embed | pro | social
facebook-page | pro | social
table-of-contents | pro | table-of-contents
archive-posts | pro | theme-builder
archive-title | pro | theme-builder
page-title | pro | theme-builder
post-content | pro | theme-builder
post-excerpt | pro | theme-builder
post-featured-image | pro | theme-builder
post-title | pro | theme-builder
site-logo | pro | theme-builder
site-title | pro | theme-builder
author-box | pro | theme-elements
breadcrumbs | pro | theme-elements
post-comments | pro | theme-elements
post-info | pro | theme-elements
post-navigation | pro | theme-elements
search-form | pro | theme-elements
sitemap | pro | theme-elements
video-playlist | pro | video-playlist

### Pro — WooCommerce (requires WooCommerce plugin)

wc-add-to-cart | pro | woocommerce
wc-archive-products | pro | woocommerce (current)
woocommerce-archive-products | pro | woocommerce (deprecated)
wc-categories | pro | woocommerce
wc-elements | pro | woocommerce (single-product elements)
wc-products | pro | woocommerce (current)
woocommerce-products | pro | woocommerce (deprecated)
wc-single-elements | pro | woocommerce
woocommerce-archive-description | pro | woocommerce
woocommerce-breadcrumb | pro | woocommerce
woocommerce-cart | pro | woocommerce
woocommerce-category-image | pro | woocommerce
woocommerce-checkout-page | pro | woocommerce
woocommerce-menu-cart | pro | woocommerce
woocommerce-my-account | pro | woocommerce
woocommerce-notices | pro | woocommerce
woocommerce-product-add-to-cart | pro | woocommerce
woocommerce-product-additional-information | pro | woocommerce
woocommerce-product-content | pro | woocommerce
woocommerce-product-data-tabs | pro | woocommerce
woocommerce-product-images | pro | woocommerce
woocommerce-product-meta | pro | woocommerce
woocommerce-product-price | pro | woocommerce
woocommerce-product-rating | pro | woocommerce
woocommerce-product-related | pro | woocommerce
woocommerce-product-short-description | pro | woocommerce
woocommerce-product-stock | pro | woocommerce
woocommerce-product-title | pro | woocommerce
woocommerce-product-upsell | pro | woocommerce
woocommerce-purchase-summary | pro | woocommerce

## Pro feature gates (not widgets, but commonly asked)

- Theme Builder (header/footer/single/archive/search-results/error-404/loop-item) | pro | theme-builder
- Display Conditions (theme templates) | pro | display-conditions
- Popup Builder | pro | popup
- Custom CSS per element | pro | custom-css
- Custom Attributes | pro | custom-attributes
- Custom Code (site-wide head/body) | pro | custom-code
- Role Manager | pro | role-manager
- Motion FX (mouse/scroll) | pro | motion-fx
- Sticky Effects | pro | sticky
- Scroll Snap | pro | scroll-snap
- Page Transitions | pro | page-transitions
- Forms (widget + integrations) | pro | forms
- Dynamic Tags — ACF / Pods / Toolset / advanced post fields | pro | dynamic-tags
- Loop Builder / Loop Carousel / Loop Grid / Taxonomy Filter | pro | loop-builder, loop-filter
- WooCommerce Builder | pro | woocommerce
- Mega Menu | pro | mega-menu
- Off-Canvas | pro | off-canvas

## Pro form submit actions

`elementor-pro/modules/forms/actions/*.php`:
email, email2, redirect, webhook, mailchimp, mailerlite, mailpoet, mailpoet3, drip, convertkit, getresponse, activecampaign, slack, discord, activity-log, cf7db. All Pro.

## Pro dynamic-tag groups

ACF, Pods, Toolset (gated by license features in `elementor-pro/modules/dynamic-tags/module.php:33-37`). Built-in Pro groups: author, post, comments, site, archive, media, action, woocommerce.

## Notes / gotchas

- Free `link-in-bio` ships one variant; Pro adds `link-in-bio-var-2..7`.
- Free `floating-buttons` ships `contact-buttons` + `floating-bars-var-1`; Pro adds the rest.
- `inner-section` and `sidebar` are legacy — atomic editor uses `e-flexbox` / `e-div-block` instead.
- `section`, `column`, `container` are elements not widgets — they appear in the "Free — elements" section above. Atomic editor replaces them with `e-div-block` / `e-flexbox`.
- `archive-products` and `products` have `-deprecated` Pro variants kept for old data; new ones are `wc-archive-products` and `wc-products`.
