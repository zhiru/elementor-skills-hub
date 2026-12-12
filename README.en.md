# Elementor Skills Hub

**English** · [Português (Brasil)](README.md)

Build pages that site owners can edit visually. This hub brings together **20 skills from five projects** and a Portuguese-language entry point called `elementor-native`.

[Download the skill](https://github.com/zhiru/elementor-skills-hub/releases/latest/download/elementor-native.zip) · [Browse all 20 guides](CATALOG.en.md) · [Read the workflow](GUIDE.en.md) · [Credits and licenses](CREDITS.en.md)

## Install

1. Download the release asset named `elementor-native.zip`. Extract the single `elementor-native` directory.
2. Place it under `$CODEX_HOME/skills/` for Codex, falling back to `~/.codex/skills/` if the variable is unset. For Claude Code, use `~/.claude/skills/`.
3. Start a new session and confirm that the folder contains `elementor-native/SKILL.md` directly.

The ZIP exposes one skill. Its bundled references keep both guides named `elementor-mcp` available without a naming conflict. The download contains instructions, templates and local tools. Remote editing requires a separate connection to an authorized WordPress site. No installer runs automatically.

## Try it

> Use $elementor-native to turn this HTML page into an Elementor draft. Preserve the visual identity and reversible scroll effects. Give each heading, image, paragraph and button its own editable controls. Identify any Pro dependencies and test the mobile and desktop layouts. Report the results in English.

## Choose a resource

| Task | Start here |
|---|---|
| Migrate an existing page | [Editing workflow](GUIDE.en.md) and [Mekko Digital](upstream/mekko-digital/skills/elementor-design-to-page/SKILL.md) |
| Connect through MCP | [Michael Wender](upstream/mwender/SKILL.md) and [Emery Simeon](upstream/emersimeon/files/SKILL.md) |
| Build importable kits | [AK Elementor Studio](upstream/abanoubkhaliil/SKILL.md) |
| Plan a B2B site | [Javen’s workflow](upstream/javen-wangjunren/README_EN.md) |
| Test editability and animation | [Review checklist](GUIDE.en.md#verify-the-result) |

## Agent Ready, SEO, AEO and GEO

[English workflow](skills/elementor-native/references/agent-ready.en.md) · [Português (Brasil)](skills/elementor-native/references/agent-ready.md)

Compare a scan with saved HTML, sitemap and llms.txt files. Try the offline checker with synthetic data.

```sh
python skills/elementor-native/scripts/agent_ready.py --report skills/elementor-native/assets/agent-ready.example.json
```

## Audit an export

Run this command from the cloned repository with Python 3.10 or later. The [example](skills/elementor-native/assets/exemplo.json) contains two containers, two headings, two text editors and a button.

```sh
python skills/elementor-native/scripts/auditar.py skills/elementor-native/assets/exemplo.json --estrito
```

Replace the example path with a JSON template, a list of elements or a REST response containing `meta._elementor_data`. No data leaves your machine. The report uses Portuguese keys. `elementos` counts elements, `tipos` groups them by type, `erros` lists structural problems and `revisar` lists warnings such as HTML widgets. Exit code 0 means the checks passed, 1 indicates errors or strict-mode warnings and 2 indicates an input or format problem. Confirm actual editability in Elementor.

## Build and test

```sh
python -m unittest discover -s tests -v
python tools/empacotar.py
```

The build creates `dist/elementor-native.zip` and its SHA-256 checksum. The [original sources](upstream/) include installers, illustrations and demo videos omitted from the compact ZIP. Review [pinned commits](sources.json) and [licenses](CREDITS.en.md) before redistributing.

This project is independent of Elementor.
