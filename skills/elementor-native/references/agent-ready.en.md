# Agent Ready, SEO and AI answers

[Português (Brasil)](agent-ready.md)

Use this guide on WordPress sites you are authorized to review. Track the domain scan, the published page and the files the scanner could actually read separately. Elementor's score reflects that scanner's checks. It cannot predict search rankings, AI citations or conversions.

## Reproduce the checks

1. In **Elementor → Agent Ready**, record the scan date, score, checks, sampled pages and enabled modules. If your MCP connection offers it, start with `agent_ready_scan` and `action=read`. Check `retryAt` before using `action=run`. A new run updates the saved report.
2. Outside the admin session, open the home page, the canonical URL, the sitemap index referenced in robots.txt and the page sitemap linked by that index. Check status, content type and body. A challenge can return HTTP 200. Check the exact canonical against a page's `url` entry and its direct `loc` child.
3. Save the original HTML, the XML with a `urlset` root, llms.txt and the scan JSON if available. Use reasonably sized files. Keep client data, cookies, full reports and admin exports out of version control. The bundled sample is synthetic.

From the skill directory, run with Python 3.10 or newer.

```sh
python scripts/agent_ready.py --report assets/agent-ready.example.json
python scripts/agent_ready.py --html page.html --url https://example.org/about/ --sitemap pages.xml --llms llms.txt
```

Combine flags as needed. The script works offline and accepts `checks` at the JSON root or inside `report`. Exit code 0 means parsing completed, even when findings need review. Exit code 2 means invalid input. The script counts tags and identifies schema types. Review wording, visibility and entity relationships separately.

| Evidence | Interpretation and action |
|---|---|
| `verify_access` | Messages mention access errors or timeouts. Compare timestamps and URLs with provider logs. Verify service identity before considering exceptions. Keep site protections in place. |
| `review` | Failed or partial checks. Inspect the output and identify which component owns it. |
| `unscored` or `unknown` | Zero possible points, excluded check or unrecognized state. Read the original finding before prioritizing. |
| Sitemap exists but page is missing | Check indexability, canonical, exclusions and caches. If authorized, regenerate the index through its plugin, restore temporary settings and inspect the public XML again. |
| `heading_first` is false | Identify the llms.txt generator. Keep one provider. Check that the first heading identifies the organization and that linked resources are public and current. |
| Enabled module fails a check | Compare actual delivery with the dashboard, including caches, initial HTML and JavaScript resources. Expose WebMCP actions only for an authorized use case. |

## Company pages

- Ground the organization, services, audience and locations in verified sources. Review the SEO plugin's global identity too. Keep personal author details separate from the business identity.
- Include a clear H1, title, description, language, canonical and internal links. Start with a direct answer. Address real questions. Check contact and privacy pages and button destinations.
- Review the complete graph. An `AboutPage` can identify the `Organization` through `about`. Use stable IDs. Avoid news markup on institutional pages and disconnected copies of the same entity. Match structured FAQs to visible questions and answers.
- Preserve the URL, back up the existing page and check pending revisions before migrating. For preview errors with HTTP 500, test Canvas on a draft and add the header and footer back separately. Check forms and anchors in each configuration. Treat isolation as a local diagnostic step.
- Verify in the editor and again as a signed-out visitor. Test images, reversible motion, reduced motion and structured data. Revalidate relevant caches only. Report confirmed results, inconclusive checks and next actions separately.

## References

See [Elementor modules](https://elementor.com/help/understand-elementor-agent-ready-for-ai-integration/), [Rank Math sitemap caching](https://rankmath.com/kb/exclude-sitemaps-from-caching/) and [AboutPage](https://schema.org/AboutPage).
