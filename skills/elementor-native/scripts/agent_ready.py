"""Offline checks for saved Elementor Agent Ready reports and public files."""
import argparse
import json
import re
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = Counter()
        self.canonicals = []
        self.types = set()
        self.ld = None

    def start_schema(self, obj):
        if isinstance(obj, list):
            for item in obj:
                self.start_schema(item)
        elif isinstance(obj, dict):
            names = obj.get("@type", [])
            for name in names if isinstance(names, list) else [names]:
                if isinstance(name, str) and re.fullmatch(r"[A-Za-z0-9_-]{1,64}", name):
                    self.types.add(name)
            for value in obj.values():
                if isinstance(value, (list, dict)):
                    self.start_schema(value)

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        if tag in ("h1", "title"):
            self.tags[tag] += 1
        if tag == "html" and a.get("lang"):
            self.tags["lang"] += 1
        if tag == "meta" and a.get("content", "").strip():
            name = a.get("name", "").lower()
            if name == "description":
                self.tags[name] += 1
            if name == "robots" and re.search(r"\b(noindex|none)\b", a["content"], re.I):
                self.tags["noindex"] += 1
        if tag == "link" and "canonical" in a.get("rel", "").lower().split():
            self.canonicals.append(a.get("href", ""))
        if tag == "script" and a.get("type", "").lower() == "application/ld+json":
            self.ld = []
        for kind in a.get("itemtype", "").split():
            if kind.startswith(("https://schema.org/", "http://schema.org/")):
                self.start_schema({"@type": kind.rsplit("/", 1)[-1]})

    def handle_data(self, data):
        if self.ld is not None:
            self.ld.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self.ld is not None:
            try:
                self.start_schema(json.loads("".join(self.ld)))
            except ValueError:
                self.tags["invalid_jsonld"] += 1
            self.ld = None

    def summary(self):
        return {
            **{k: self.tags[k] for k in ("title", "description", "h1", "lang", "noindex", "invalid_jsonld")},
            "canonical_count": len(self.canonicals),
            "schema_types": sorted(self.types),
        }


def triage(data):
    if not isinstance(data, dict):
        raise ValueError
    report = data.get("report", data)
    if not isinstance(report, dict) or not isinstance(report.get("checks"), list):
        raise ValueError
    groups = {"verify_access": [], "review": [], "unscored": [], "unknown": []}
    status = Counter()
    for row in report["checks"]:
        if not isinstance(row, dict):
            raise ValueError
        name = row.get("id")
        if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9_-]{1,80}", name):
            raise ValueError
        state = row.get("status")
        if state not in ("pass", "fail", "partial", "na"):
            state = "unknown"
        status[state] += 1
        if state in ("pass", "na"):
            continue
        message = str(row.get("message", ""))
        if state == "unknown":
            key = "unknown"
        elif row.get("scorable") is False or row.get("possible") == 0:
            key = "unscored"
        elif re.search(r"\b(401|403|429|waf|challenge|challenged|blocked|timeout)\b", message, re.I):
            key = "verify_access"
        else:
            key = "review"
        groups[key].append(name)
    score = report.get("score")
    return {"reported_score": round(score, 2) if type(score) in (int, float) and 0 <= score <= 100 else None,
            "status": dict(status), **groups}


def in_sitemap(xml, canonical):
    if "<!DOCTYPE" in xml.upper():
        raise ValueError
    root = ET.fromstring(xml)
    if root.tag.split("}")[-1] != "urlset":
        raise ValueError("Use the page sitemap, not the index")
    return any((loc.text or "").strip() == canonical for loc in root.findall("./{*}url/{*}loc"))


def read(path):
    return path.read_text(encoding="utf-8-sig")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for flag in ("report", "html", "sitemap", "llms"):
        parser.add_argument("--" + flag, type=Path)
    parser.add_argument("--url", help="Expected canonical URL for exact comparison")
    args = parser.parse_args()
    if not any((args.report, args.html, args.llms, args.sitemap)):
        parser.error("Supply at least one saved file")
    out = {}
    try:
        if args.report:
            out["scan"] = triage(json.loads(read(args.report)))
        url = args.url
        if args.html:
            page = Page()
            page.feed(read(args.html))
            page.close()
            out["page"] = page.summary()
            if url:
                out["page"]["canonical_matches"] = page.canonicals == [url]
            elif len(page.canonicals) == 1:
                url = page.canonicals[0]
        if args.sitemap or args.llms:
            if not url or urlsplit(url).scheme not in ("http", "https") or not urlsplit(url).hostname:
                parser.error("Supply --url or HTML with a single absolute canonical")
        if args.sitemap:
            out["sitemap_contains_url"] = in_sitemap(read(args.sitemap), url)
        if args.llms:
            guide = read(args.llms).lstrip()
            out["llms"] = {"heading_first": guide.startswith("# "),
                           "has_exact_markdown_link": url in re.findall(r"\]\(([^)\s]+)\)", guide)}
    except (OSError, ValueError, ET.ParseError, RecursionError) as err:
        print(f"Invalid input ({type(err).__name__}). Check file format and use a urlset for XML.", file=sys.stderr)
        return 2
    print(json.dumps(out, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
