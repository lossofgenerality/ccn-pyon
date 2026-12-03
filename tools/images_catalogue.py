# © Computational Classnotes · CC BY-NC-SA 4.0
# Writes paper/IMAGES-catalogue.tex from paper/IMAGES.md: every image of the paper with its explanation underneath. Then: cd paper; xelatex IMAGES-catalogue.tex (twice).
import re, pathlib
P = pathlib.Path("/home/claude/ccn-pyon/paper")
md = (P / "IMAGES.md").read_text()
EMO = {"💡": "bulb", "🌑": "moon", "💫": "dizzy", "▶": "play", "🎲": "dice", "🔁": "again", "💬": "speech", "💤": "zzz", "❤️": "heart", "❤": "heart", "📱": "phone", "❓": "help", "👋": "wave", "⬇️": "down", "↻": "update", "⚙️": "gear", "⚙": "gear", "⤴": "jumpa"}
def tex(s):
    s = s.replace("\\", "\\textbackslash{}")
    for a, b in [("&", "\\&"), ("%", "\\%"), ("#", "\\#"), ("_", "\\_"), ("~", "\\textasciitilde{}"), ("^", "\\^{}")]:
        s = s.replace(a, b)
    s = re.sub(r"`([^`]+)`", r"\\texttt{\1}", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"\\textbf{\1}", s)
    s = re.sub(r"\*([^*]+)\*", r"\\emph{\1}", s)
    for e, n in sorted(EMO.items(), key=lambda x: -len(x[0])):
        s = s.replace(e, "\\E{" + n + "}")
    s = s.replace("⚑", "\\sym{⚑}").replace("→", "\\sym{→}").replace("↑", "\\sym{↑}").replace("×", "\\(\\times\\)").replace("−", "\\(-\\)")
    s = re.sub(r"([\u3040-\u30ff\u4e00-\u9fff]+)", r"\\jp{\1}", s)
    return s
def cells(line): return [c.strip() for c in line.strip().strip("|").split("|")]
sections = re.split(r"\n## ", md)
out = []
for sec in sections[1:]:
    title = sec.split("\n", 1)[0]
    rows = [cells(l) for l in sec.split("\n") if l.startswith("| `")]
    out.append("\\section*{" + tex(title) + "}")
    intro = [l for l in sec.split("\n")[1:] if l.strip() and not l.startswith("|")]
    if intro: out.append(tex(" ".join(intro[:1])) + "\n")
    if title.startswith("4.") or title.startswith("5."):
        # keys: possibly several files per row
        items = []
        for r in rows:
            files = re.findall(r"`([^`]+\.png)`", r[0])
            label = r[1]; what = r[2] if len(r) > 2 else ""
            names = [x.strip() for x in label.replace("the four arrows", "up, down, left, right").replace("who acts", "Mochi, Onigiri, both").split(",")]
            for n, f in enumerate(files):
                items.append((f, names[n] if len(names) == len(files) else label, what))
        if title.startswith("5."):
            items = [("ccn-brand-stacked.png", "the Computational Classnotes logo", "on the paper's front page, 5.6 cm wide")]
        out.append("\\begin{center}")
        for k, (f, label, what) in enumerate(items):
            path = ("keys/" + f) if f != "ccn-brand-stacked.png" else f
            w = "0.155\\textwidth" if f != "ccn-brand-stacked.png" else "0.6\\textwidth"
            out.append("\\begin{minipage}[t]{" + w + "}\\centering\\includegraphics[width=0.62\\linewidth]{" + path + "}\\\\[2pt]{\\scriptsize\\texttt{" + tex(f) + "}\\\\ \\textbf{" + tex(label) + "}\\\\ " + tex(what) + "}\\end{minipage}" + ("\\hfill" if (k % 6) != 5 else "\\\\[10pt]"))
        out.append("\\end{center}")
        continue
    out.append("\\begin{center}")
    for k, r in enumerate(rows):
        f = re.search(r"`([^`]+)`", r[0]).group(1)
        if len(r) == 4:   # stories: file, story, what, paper
            cap = "\\textit{" + tex(r[1]) + "}\\\\ " + tex(r[2]); where = r[3]
        else:
            cap = tex(r[1]); where = r[2]
        out.append("\\begin{minipage}[t]{0.31\\textwidth}\\centering\\includegraphics[width=\\linewidth,frame]{figures/" + f + "}\\\\[3pt]"
                   "{\\footnotesize\\raggedright\\texttt{" + tex(f) + "}\\\\ " + cap + "\\\\ \\textcolor{pyon}{" + ("Paper: " if not where.startswith("not") else "") + tex(where) + "}\\par}\\end{minipage}" + ("\\hfill" if (k % 3) != 2 else "\\\\[12pt]"))
    out.append("\\end{center}\\clearpage")
head = r"""\documentclass[11pt,a4paper]{article}
\usepackage{fontspec}\setmainfont{Latin Modern Roman}\setmonofont{DejaVu Sans Mono}[Scale=0.82]
\newfontfamily\jpfont{Noto Serif CJK JP}[Scale=0.92]\newfontfamily\symfont{DejaVu Sans}[Scale=0.9]
\usepackage[margin=18mm]{geometry}\usepackage{graphicx}\usepackage[export]{adjustbox}\usepackage{xcolor}\usepackage[hidelinks]{hyperref}
\definecolor{pyon}{HTML}{C2410C}
\newcommand{\jp}[1]{{\jpfont #1}}\newcommand{\sym}[1]{{\symfont #1}}
\newcommand{\E}[1]{\raisebox{-0.14em}{\includegraphics[height=0.95em]{keys/emo-#1.png}}}
\setlength{\parindent}{0pt}
\begin{document}
\includegraphics[width=5cm]{ccn-brand-stacked.png}\par\vspace{8mm}
{\LARGE\bfseries The images of the Pyon paper, with what each shows\par}\vspace{3mm}
{\large \emph{Pyon: a picture language for children in which a line is a product}\par}\vspace{2mm}
December 2026 \textperiodcentered{} DOI: \href{https://doi.org/10.13140/RG.2.2.22314.25287}{10.13140/RG.2.2.22314.25287}\par
Dara O Shayda and Hikari Noor Hoshino (\jp{星野ヌール}) \textperiodcentered{} AI System Programming Laboratory, Computational Classnotes\par\vspace{6mm}
Every image in the paper, each shown with its explanation underneath: its file name, what it shows, and where the paper uses it. The phone screens were taken on 2 December 2026 from the live game, playing the answers PyonKernel in the CCN Cloud had returned; the notebook pages are printed from \emph{Pyon Codexplained}. The screens show the old again key; \texttt{keys/again.png} is the new one.\par\vspace{4mm}
{\small © Computational Classnotes \textperiodcentered{} CC BY-NC-SA 4.0}
\clearpage
"""
(P / "IMAGES-catalogue.tex").write_text(head + "\n".join(out) + "\n\\vfill{\\small © Computational Classnotes \\textperiodcentered{} CC BY-NC-SA 4.0}\n\\end{document}\n")
print("ok")
