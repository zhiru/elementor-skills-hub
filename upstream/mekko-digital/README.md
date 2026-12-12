# elementor-skills

A bundle of Claude Code **skills** for building and debugging on **Elementor** (free + Pro) WordPress sites. Seven lean, narrowly-scoped skills that load only when the conversation actually needs them — none of them read more than ~80 lines of markdown into your context.

What they cover:

- **Custom widgets** — scaffold a classic `Widget_Base` widget or a 4.0 `Atomic_Widget_Base` widget, including controls, render/content_template, skins, and Pro base classes (`Posts_Base`, `Carousel_Base`, `Theme_Elements_Widget_Base`, WooCommerce bases).
- **Pro Form submit actions** — extend `Action_Base`, register on `elementor_pro/forms/actions/register`, handle `run()` / `register_settings_section()` / `on_export()`.
- **Dynamic tags** — register a free `Tag` or `Data_Tag` (or Pro license-gated variant), choose categories (TEXT / URL / IMAGE / COLOR / GALLERY / POST_META / …), wire into `elementor/dynamic_tags/register`.
- **Theme Builder locations** — register a custom Pro theme location (`elementor/theme/register_locations` → `register_location()`), trigger output via your hook, optionally remove default theme callbacks once Elementor takes over.
- **Render debug** — triage blank / stale / broken Elementor pages: editor-blank vs preview-blank vs frontend-stale, `_elementor_data` corruption, CSS regen, asset-registry staleness, atomic 4.0 (`e-*`) prop-schema mismatches, twig template gotchas, Pro overrides silently replacing free widgets.
- **Feature lookup** — answer "is this widget / theme builder / popup / loop / dynamic tag / motion FX free or Pro?" from a verified matrix of every widget and element in both plugins (free core, free modules, atomic 4.0, all Pro modules, WooCommerce).
- **Deploy & verify** — install scaffolded code onto a live/staging site and prove it works: write the file, activate, assert the widget / dynamic tag / form action / theme location actually **registered** (`wp eval`), render-check it headlessly, flush CSS. Runs over **wp-cli** (incl. `docker exec` for containerized sites) or an MCP runtime like **Novamira** when one is connected.

Verified against **Elementor 3.x/4.x** source and **Elementor Pro 4.0.4** source. Each skill cites file paths and line ranges from the actual plugin code so you can jump to the canonical implementation; nothing is hallucinated.

> Skills are **lean at runtime**. Each `SKILL.md` is hard-capped (≤80 lines); long lookups and examples live in bundled `resources/*.md` files that the skill instructs Claude to read only when relevant. The free-vs-Pro widget matrix alone covers 100+ widgets and elements.

## Repository layout

```
elementor-skills/
├── .claude-plugin/
│   ├── plugin.json          # Claude plugin manifest
│   └── marketplace.json     # Claude marketplace manifest (this repo as a marketplace)
├── skills/
│   ├── elementor-widget-create/
│   │   ├── SKILL.md
│   │   └── resources/widget-create-examples.md
│   ├── elementor-form-action/
│   │   └── SKILL.md
│   ├── elementor-dynamic-tag/
│   │   └── SKILL.md
│   ├── elementor-theme-builder-location/
│   │   └── SKILL.md
│   ├── elementor-debug-render/
│   │   ├── SKILL.md
│   │   └── resources/debug-checklist.md
│   ├── elementor-feature-lookup/
│   │   ├── SKILL.md
│   │   └── resources/free-vs-pro.md
│   └── elementor-deploy-verify/
│       ├── SKILL.md
│       └── resources/
│           ├── verify-snippets.md
│           └── wp-cli-reference.md
├── README.md
└── LICENSE
```

## Install — Claude plugin marketplace

This repository is itself a marketplace (`.claude-plugin/marketplace.json`) hosting one plugin (`.claude-plugin/plugin.json`); the six skills are auto-discovered from `skills/`.

```bash
# add this repo as a marketplace (github owner/repo, git URL, or local path all work)
claude plugin marketplace add mekko-digital/elementor-skills
# or, after cloning:  claude plugin marketplace add ./elementor-skills

# install the plugin
claude plugin install elementor-skills@elementor-skills-marketplace
```

Once installed, all six skills are available in Claude Code (namespaced as `elementor-skills:elementor-widget-create`, `elementor-skills:elementor-form-action`, etc.) and each activates automatically from its description when you ask about that topic.

## Install — manual copy

If you'd rather not use the marketplace, clone the repo and drop the skill folders into your Claude skills directory:

```bash
git clone https://github.com/mekko-digital/elementor-skills.git
cp -r elementor-skills/skills/* ~/.claude/skills/     # user scope
# or:
cp -r elementor-skills/skills/* ./.claude/skills/     # project scope
```

Each skill is a self-contained folder (`SKILL.md` + optional `resources/`); they don't depend on each other.

## Using the skills

Inside Claude Code, just describe what you're doing on Elementor — the right skill will trigger from its description:

- *"Add a custom Elementor widget that shows recent posts with a thumbnail"* → `elementor-widget-create`
- *"Make a custom Elementor Pro form action that posts to our CRM"* → `elementor-form-action`
- *"Register a dynamic tag that returns the current user's avatar URL"* → `elementor-dynamic-tag`
- *"I want a new Theme Builder location called `before_content`"* → `elementor-theme-builder-location`
- *"My widget shows up in the editor but the frontend is blank"* → `elementor-debug-render`
- *"Is the Loop Grid free or Pro?"* / *"Does Theme Builder ship in free Elementor?"* → `elementor-feature-lookup`
- *"Deploy this widget to my staging site and confirm it registers"* / *"Did my dynamic tag actually load?"* → `elementor-deploy-verify`

You can also invoke any skill explicitly with `/elementor-skills:<skill-name>`.

## Scope (what these skills do **not** do)

- The six authoring/debug skills produce code and recommendations only — they don't touch your site. Execution is opt-in and isolated to **`elementor-deploy-verify`**, which runs over wp-cli (or an MCP runtime like Novamira) and is **staging-only by design**; it never targets production. If you want a similar live-execution skill for ACF, see [`mekko-digital/acf-skill`](https://github.com/mekko-digital/acf-skill).
- They do not generate full plugin scaffolding (no `composer.json`, no autoloader). They scaffold the Elementor-facing PHP class and registration glue; you wire it into your own plugin.
- They do not cover third-party Elementor addons (Crocoblock JetEngine, Essential Addons, Premium Addons, Hello+, etc.) — only stock Elementor and Elementor Pro.

## Requirements

- Claude Code (CLI, IDE extension, or web app) with plugin marketplace support, **or** any Claude Code installation if you copy the skills manually.
- An Elementor site to apply the output to. The skills were verified against Elementor 3.x/4.x free source and Elementor Pro 4.0.4 source — newer versions are very likely fine; if Elementor Pro renames a hook, the skill's file-line citations will tell you exactly where to re-verify.

## Credits

Built by the **[Mekko Digital](https://mekkodigital.com)** team — a small studio that ships fast Webflow & Fullstack MVP solutions. If this saves your team hours of digging through Elementor source, star the repo and tell us in [Discussions](https://github.com/mekko-digital/elementor-skills/discussions). We'll keep it up to date as Elementor evolves.

Check out our other free tools at **[Mekko Tools](https://mekko.tools/)**.

**Tayyab Ul Islam**

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat&logo=github&logoColor=white)](https://github.com/tayyabulislam16)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=flat&logo=linkedin&logoColor=white)](https://linkedin.com/in/tayyabulislam16)
[![X](https://img.shields.io/badge/X-000000?style=flat&logo=x&logoColor=white)](https://x.com/tayyabulislam16)
[![Facebook](https://img.shields.io/badge/Facebook-1877F2?style=flat&logo=facebook&logoColor=white)](https://www.facebook.com/tayyabulislam16)
[![Upwork](https://img.shields.io/badge/Upwork-6FDA44?style=flat&logo=upwork&logoColor=white)](https://www.upwork.com/freelancers/tayyabulislam16)
[![WhatsApp](https://img.shields.io/badge/WhatsApp-25D366?style=flat&logo=whatsapp&logoColor=white)](https://wa.me/923060282032)

**Hamza Zafar**

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat&logo=github&logoColor=white)](https://github.com/thehamzazafar)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=flat&logo=linkedin&logoColor=white)](https://linkedin.com/in/thehamzazafar)
[![X](https://img.shields.io/badge/X-000000?style=flat&logo=x&logoColor=white)](https://x.com/thehamzazafar)
[![Facebook](https://img.shields.io/badge/Facebook-1877F2?style=flat&logo=facebook&logoColor=white)](https://www.facebook.com/thehamzazafar)
[![Upwork](https://img.shields.io/badge/Upwork-6FDA44?style=flat&logo=upwork&logoColor=white)](https://www.upwork.com/freelancers/~01e0b93aab3dc4cc0d)
[![WhatsApp](https://img.shields.io/badge/WhatsApp-25D366?style=flat&logo=whatsapp&logoColor=white)](https://wa.me/923148023751)

## License

MIT — see [LICENSE](LICENSE).
