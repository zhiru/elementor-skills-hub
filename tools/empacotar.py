"""Gera uma skill única para uso local sem executar instaladores de terceiros."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED, ZipInfo
import json
import hashlib

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "elementor-native"


def build():
    out = ROOT / "dist" / "elementor-native.zip"
    out.parent.mkdir(exist_ok=True)
    contents = {}
    for base, prefix in [(SKILL, ""), (ROOT / "upstream", "references/biblioteca/")]:
        for path in sorted(base.rglob("*")):
            if path.is_symlink():
                raise ValueError(path)
            if not path.is_file() or "__pycache__" in path.parts:
                continue
            rel = path.relative_to(base)
            if prefix:
                if path.suffix.lower() not in {".md", ".json", ".yaml", ".php", ".css", ".js", ".html", ".py"} and path.name != "LICENSE":
                    continue
                if any(part.startswith(".") for part in rel.parts):
                    continue
                if path.name == "SKILL.md":
                    rel = rel.with_name("GUIA.md")
            data = path.read_bytes()
            if prefix and path.suffix == ".md":
                data = data.replace(b"SKILL.md", b"GUIA.md")
            contents[prefix + rel.as_posix()] = data
    for name in ("LICENSE", "CREDITOS.md", "sources.json"):
        contents[name] = (ROOT / name).read_bytes()
    count = sum(key.endswith("/GUIA.md") for key in contents)
    if count != 20 or sum(k.endswith("SKILL.md") for k in contents) != 1:
        raise ValueError("Confira fontes e possíveis conflitos de descoberta")
    for src in json.loads(contents["sources.json"]):
        key = "references/biblioteca/" + src["folder"] + "/"
        if key + "LICENSE" not in contents and b"## License\n\nMIT" not in contents[key + "README.md"].replace(b"\r\n", b"\n"):
            raise ValueError("Confira o aviso de licença de " + src["repo"])
    with ZipFile(out, "w") as z:
        for k, data in sorted(contents.items()):
            entry = ZipInfo("elementor-native/" + k)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            z.writestr(entry, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(out) as z:
        if z.testzip() is not None:
            raise ValueError("ZIP corrompido")
    checksum = hashlib.sha256(out.read_bytes()).hexdigest()
    out.with_suffix(".zip.sha256").write_text(checksum + "  " + out.name + "\n", encoding="ascii")
    print(f"{count} guias, {len(contents)} arquivos, SHA-256 {checksum}")


if __name__ == "__main__":
    build()
