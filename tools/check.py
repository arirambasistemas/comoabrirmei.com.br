"""Confere links internos, âncoras, títulos e descrições. Uso: python3 tools/check.py [preview|dist]"""
import pathlib, re, sys, html
from urllib.parse import urlparse, unquote
mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
root = pathlib.Path(__file__).resolve().parent.parent / mode
pages = sorted(root.rglob("*.html"))
ids = {}
for f in pages:
    s = f.read_text(encoding="utf-8")
    ids[f] = set(re.findall(r'\bid="([^"]+)"', s))
errs, titles, descs = [], {}, {}
for f in pages:
    s = f.read_text(encoding="utf-8")
    t = re.search(r"<title>(.*?)</title>", s, re.S).group(1)
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    rel = f.relative_to(root)
    titles.setdefault(t, []).append(str(rel))
    if d: descs.setdefault(d.group(1), []).append(str(rel))
    # h1 count
    h1 = len(re.findall(r"<h1[ >]", s))
    if h1 != 1: errs.append(f"{rel}: {h1} <h1>")
    if len(html.unescape(t)) > 75: errs.append(f"{rel}: título longo ({len(t)})")
    if d and len(html.unescape(d.group(1))) > 165: errs.append(f"{rel}: descrição longa ({len(d.group(1))})")
    for m in re.finditer(r'(?:href|src)="([^"]+)"', s):
        u = m.group(1)
        if u.startswith(("http", "mailto:", "data:", "tel:")): continue
        path, _, frag = u.partition("#")
        if path == "":
            target = f
        else:
            base = f.parent if not path.startswith('/') else root
            target = (base / unquote(path).lstrip('/')).resolve()
            if target.is_dir(): target = target / "index.html"
        if not target.exists():
            errs.append(f"{rel}: link quebrado {u}")
            continue
        if frag and target.suffix == ".html":
            tid = ids.get(target)
            if tid is None:
                tid = set(re.findall(r'\bid="([^"]+)"', target.read_text(encoding="utf-8")))
            if frag not in tid and frag not in ("conteudo",):
                errs.append(f"{rel}: âncora ausente {u}")
    for m in re.finditer(r'<use href="#([^"]+)"', s):
        if m.group(1) not in ids[f]: errs.append(f"{rel}: ícone ausente #{m.group(1)}")
    if "@" in re.sub(r'href="mailto:[^"]*"|contato@comoabrirmei\.com\.br|<script.*?</script>|<style.*?</style>', "", s, flags=re.S) and re.search(r'href="@', s):
        errs.append(f"{rel}: token de link sem resolver")
    if "{{" in s: errs.append(f"{rel}: placeholder {{ }} sobrando")
    if "<!--FAQ-->" in s or "<!--AVISO-->" in s or "<!--SOURCES" in s: errs.append(f"{rel}: marcador sobrando")
for t, fs in titles.items():
    if len(fs) > 1: errs.append(f"título repetido {t!r}: {fs}")
for d, fs in descs.items():
    if len(fs) > 1: errs.append(f"descrição repetida: {fs}")
print(f"{len(pages)} páginas verificadas")
print("\n".join(errs) if errs else "sem erros")
