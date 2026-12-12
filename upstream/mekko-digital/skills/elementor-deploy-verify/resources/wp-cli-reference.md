# Runtime reference — wp-cli, Docker, MCP

## How to reach the site

### Plain wp-cli (shell on the host)
```bash
cd /path/to/wordpress && wp <command>
```

### Containerized site (Docker)
The WP root is usually `/var/www/html`. wp-cli often runs as root in the container, which needs `--allow-root`:
```bash
docker exec <wp-container> sh -c 'cd /var/www/html && wp <command> --allow-root'
# copy a plugin/mu-plugin in:
docker cp ./my-ext <wp-container>:/var/www/html/wp-content/plugins/my-ext
```
Find the container with `docker ps` (look for the wordpress image). The DB lives in a separate container; you don't touch it directly.

### Novamira / MCP runtime
If an MCP server (e.g. Novamira) is connected, prefer its tools over shelling out:
- file write → its write-file tool (target `wp-content/mu-plugins/...` or `wp-content/plugins/...`)
- `wp <command>` → its run-wp-cli tool
- `wp eval '<php>'` → its eval-php / run-php tool
The assertion PHP in `verify-snippets.md` is identical; only the transport changes.

## Generic deploy commands

```bash
wp plugin install elementor --activate          # install + activate free Elementor
wp plugin list                                  # status of all plugins
wp plugin activate <slug>                        # activate your scaffolded plugin
wp plugin deactivate <slug>
wp eval-file deploy-check.php                     # run a PHP file in WP context
wp eval '<php>'                                   # run inline PHP (used for all assertions)
wp post meta get <id> _elementor_data             # inspect a page's Elementor JSON
```

## Elementor's native CLI surface (verified from source)

Elementor ships only these commands — there is **no** native command to place a widget, build a
layout, or register an extension. Those are done by writing PHP (the authoring skills) or by editing
`_elementor_data` (page-building, an MCP's job), then verifying with the snippets here.

### Free — `wp elementor …`  (`elementor/modules/wp-cli/`)
| Command | Source |
|---|---|
| `flush-css` | `modules/wp-cli/command.php:42` |
| `system-info` | `command.php:86` |
| `replace-urls <from> <to>` | `command.php:107` |
| `sync-library` | `command.php:140` |
| `import-library <file>` | `command.php:165` |
| `update db` | `modules/wp-cli/update.php:42` |
| `library sync\|import\|import-dir\|connect\|disconnect` | `modules/wp-cli/library.php` |
| `kit export\|import\|revert` | `app/modules/import-export/wp-cli.php` |
| `experiments activate\|deactivate\|status` | `core/experiments/wp-cli.php` |

### Pro — `wp elementor-pro …`  (`elementor-pro/modules/wp-cli/`)
| Command | Source |
|---|---|
| `license activate\|deactivate` | `modules/wp-cli/license-command.php` |
| `update` | `modules/wp-cli/update.php` |
| `theme-builder clear-conditions` | `modules/wp-cli/theme-builder.php:26` |

## Useful checks

```bash
wp plugin get elementor --field=version           # confirm Elementor version
wp elementor experiments status                   # which experiments (e.g. atomic e_atomic_elements) are on
wp option get elementor_experiment-<feature>      # individual experiment flag
```

Atomic 4.0 elements / form elements are gated behind experiments AND (for form atomic elements) Pro.
If a `e-*` element won't register, check `wp elementor experiments status` first.
