"""Relatório local de estrutura de templates Elementor. Não acessa a rede."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys


def audit(document):
    if isinstance(document, dict):
        if "content" in document and isinstance(document["content"], list):
            document = document["content"]
        elif "_elementor_data" in document:
            document = document["_elementor_data"]
        elif isinstance(document.get("meta"), dict):
            document = document["meta"].get("_elementor_data")
    if isinstance(document, str):
        document = json.loads(document)
    if not isinstance(document, list) or not document:
        raise ValueError("Esperava uma lista de elementos com conteúdo.")
    counts, errors, warnings, seen = Counter(), [], [], set()
    stack = list(reversed(list(enumerate(document))))
    while stack:
        path, el = stack.pop()
        if not isinstance(el, dict):
            errors.append(f"Elemento inválido em {path}")
            continue
        eid, kind = el.get("id"), el.get("elType")
        if not isinstance(eid, str) or not eid.strip():
            errors.append(f"ID ausente ou inválido em {path}")
        elif eid in seen:
            errors.append(f"ID repetido {eid} em {path}")
        else:
            seen.add(eid)
        if not isinstance(kind, str) or not kind:
            errors.append(f"elType ausente em {path}")
            kind = "?"
        name = el.get("widgetType") if kind == "widget" else kind
        if not isinstance(name, str) or not name:
            errors.append(f"widgetType ausente em {path}")
            name = "?"
        counts[name] += 1
        settings = el.get("settings", {})
        if settings == []:
            settings = {}
        if not isinstance(settings, dict):
            errors.append(f"Configurações inválidas em {path}")
            settings = {}
        if name in ("html", "e-html", "shortcode"):
            warnings.append(f"{eid} ({name}) requer revisão de edição visual")
        if name in ("text-editor", "heading", "e-heading", "e-paragraph"):
            field = str(settings.get("editor", settings.get("title", settings.get("text", ""))))
            if re.search(r"<\s*(?:section|article|main|script|style|iframe|form|img|button)\b", field, re.I):
                warnings.append(f"{eid} contém estrutura ou código dentro de {name}")
        children = el.get("elements", [])
        if not isinstance(children, list):
            errors.append(f"Lista de filhos inválida em {path}")
        else:
            stack.extend((f"{path}/{i}", children[i]) for i in reversed(range(len(children))))
    if not set(counts).difference({"container", "section", "column", "e-flexbox", "e-grid", "e-div-block", "?"}):
        errors.append("A árvore não contém widgets de conteúdo.")
    return {"elementos": sum(counts.values()), "tipos": dict(counts), "erros": errors, "revisar": warnings}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivo", type=Path)
    parser.add_argument("--estrito", action="store_true", help="retorna 1 também para avisos")
    args = parser.parse_args()
    try:
        report = audit(json.loads(args.arquivo.read_text(encoding="utf-8-sig")))
    except (OSError, ValueError, RecursionError) as exc:
        print(f"Erro de leitura ou formato: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return int(bool(report["erros"] or (args.estrito and report["revisar"])))


if __name__ == "__main__":
    sys.exit(main())
