#!/usr/bin/env python3
# © Computational Classnotes · CC BY-NC-SA 4.0
"""Make the web page beside a Markdown document, in Pyon's document style: python3 tools/doc_page.py docs/how-pyon-reads.md"""
import pathlib, re, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
tpl = (ROOT / "src" / "doc-template.html").read_text(encoding="utf-8")
for name in sys.argv[1:]:
    md = pathlib.Path(name).resolve()
    body = subprocess.run(["pandoc", str(md), "-f", "markdown", "-t", "html5"], capture_output=True, text=True, check=True).stdout
    title = re.search(r"^# (.+)$", md.read_text(encoding="utf-8"), re.M).group(1)
    md.with_suffix(".html").write_text(tpl.replace("__TITLE__", title).replace("__BODY__", body), encoding="utf-8")
    print("Wrote", md.with_suffix(".html").name)
