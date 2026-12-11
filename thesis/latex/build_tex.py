"""Build thesis/latex/draft2.tex (and .pdf) from thesis/draft2.md with the figures.

    python build_tex.py            # writes draft2.tex and compiles draft2.pdf with xelatex, else tectonic
    python build_tex.py --doc short   # the same for short_version.md (author: Sicong Flora Gu)
    python build_tex.py --no-pdf   # writes draft2.tex only
    python build_tex.py --doc short --papersize letter   # US letter: short_version_lttrsize.tex and .pdf
    python build_tex.py --doc supplement   # technical_supplement.tex and .pdf, from docs/

thesis/draft2.md stays the single source. It is edited in Obsidian, so its math uses $...$ and
$$...$$ (Obsidian does not render \\(...\\) or \\[...\\]); pandoc reads both. Figure placements are marked in it by HTML comments,
`<!-- FIGURE key -->`, which this script replaces by LaTeX figure environments; the Obsidian embed under each marker,
`![[figNN_name.png|Fig. N. Title]]` after a blank line, shows the figure while editing and is dropped here. References
written "Fig. N" become \\ref's, so LaTeX keeps the numbering. Figures are read from
figures/out/ (from the repository root). A figure whose PDF does not exist yet (Figs. 8-10 need the Xiang et al.
data) is set as a framed placeholder that says how to produce it.

The technical supplement is built from the files of docs/, in the order of SUPPLEMENT, without changing
their text: each file's headings are shifted so that its first is a section, the anchors written as
<a id="x" name="x"></a> become pandoc identifiers, and links between the files become links within the
PDF, so the section numbers and anchors that the paper cites are kept.

Requires pandoc, and xelatex (TeX Live with unicode-math) or tectonic, and the STIX fonts.
"""

import argparse
import datetime
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FIGDIR = "../../figures/out"      # figures/out/, relative to thesis/latex/

# key -> (file, width, caption). Order of keys = order of first appearance in the text.
FIGURES = {
    "scale": ("fig06_scale", r"0.92\linewidth",
              r"\textbf{The represented scale.} (a) The logit coordinate $\zeta$ on $[-Z,Z]$, $Z=6$, with the "
              r"proportion $s$ on the top axis: the Voronoi boundaries between the counts $k/n$ at $n=10$, the "
              r"threshold $\pm\theta_L=\pm\log(2n-1)$, and the region each entry excludes ($\chi_y=1$; §3.2). "
              r"(b) The two columns of the utility basis $B$: the odd column (tilt) and the even column (width), "
              r"orthonormal under the quadrature and orthogonal to the constant field (§3.5; TSA)."),
    "network": ("fig11_network", r"\linewidth",
                r"\textbf{The network in the convention of Bogacz (2017).} Each circle is a group of units, $K$ "
                r"at the lexical and situation levels and their errors, one per grid node, and $m$ at utility and "
                r"its errors. Parallel lines are reciprocal connections, and a single line is a one-way "
                r"connection. Each line is one-to-one except the $g_S$ pair, which connects every unit through "
                r"$\theta_u B$. $g'$ is the derivative of $g$ in its argument, and the constant $\ell_0$ of $g_L$ "
                r"is not drawn. Symbols on the $g_S$ pair give the signs of terms, not of individual weights "
                r"(§3.4; TS3 §7)."),
    "fivepriors": ("fig02_five_priors", r"\linewidth",
                   r"\textbf{\textit{Some} under the five base world priors at $\Lambda=512$.} Densities over "
                   r"$\zeta=\operatorname{logit}s$ (log scale) of the base world prior, the literal listener "
                   r"$q_{\mathrm{lit}}$ and the full network $q_H$, each configuration at its own learned gain, "
                   r"$\theta_u^\ast=1580.81$, $1521.48$, $1589.49$, $1499.37$ and $1407.77$ from left to right; "
                   r"$n=10$, $Z=6$, $K=101$. Shading: the cell of \textit{all}, $[\theta_L,Z]$. Triangles: literal "
                   r"and settled modes. Panel legends: each read-out's mass on the cell of \textit{all} "
                   r"(§4.1.4; TS5)."),
    "plane": ("fig03_plane", r"\linewidth",
              r"\textbf{The concentration--lexical-strength plane.} (a) The criteria satisfied under \textit{some} "
              r"in each cell of the $\mathrm{Beta}(\alpha,1)\times\Lambda$ plane at $Z=6$, $K=101$, each cell at "
              r"its own $\theta_u^\ast$. Hatching: the entry for \textit{no} is overridden (outside H1's domain). "
              r"Dots: the base-prior mode lies inside the cell of \textit{all}. (b) The least sampled $\Lambda$ "
              r"from which each criterion holds at every larger sampled $\Lambda$ (§4.1.5; TS7)."),
    "planeZ": ("fig03s_plane_by_half_width", r"\linewidth",
               r"\textbf{The plane at five half-widths.} Panel (a) of Fig.~\ref{fig:plane} at $Z=5$, 6, 7, 8 and "
               r"10, with the node spacing held at $0.12$; encoding as in Fig.~\ref{fig:plane}a "
               r"(§§4.1.5 and 4.1.7; TS8)."),
    "cost": ("fig09_cost", r"\linewidth",
             r"\textbf{Where the criteria first hold, and what learning costs.} Under $\mathrm{Beta}(64,1)$ at "
             r"$\Lambda=512$, the state-to-error timescale separation that Eq.~(3.9) requires along the gain ray "
             r"from $0$ to $\theta_u^\ast$, with the condition number of Eq.~(6.2). Markers: onset of the mode "
             r"and mass conjunctions, the halt of the slow flow under the implemented tolerance, and "
             r"$\theta_u^\ast$ (§4.1.6; TS4, TS5; TSD)."),
    "atoms": ("fig08_atoms", r"\linewidth",
              r"\textbf{The least number of atoms.} (a) The full network's mass on the cell of \textit{all} under "
              r"\textit{some} against $n$ at $\Lambda=512$, $Z=6$; filled markers: mode position holds; ticks: "
              r"each prior's least $n$. (b) The least $n$ against $\Lambda$ at $Z=6$; open markers: a lexical "
              r"entry fails to hold at that $n$ (§4.1.7; TS8)."),
    "direction": ("fig07_mode_direction", r"0.62\linewidth",
                  r"\textbf{Direction of mode displacement under \textit{some}.} Displacement of the settled mode "
                  r"from the literal mode, in grid nodes, against the literal mode's location, for every cell of "
                  r"the $Z=6$ plane in which the mode moves (filled: in H1's domain; open: entry overridden), "
                  r"coloured by $\Lambda$, and for the four diffuse priors at $\Lambda=512$ (§4.1.7; TSA §8)."),
    "landscape": ("fig10_fit_landscape", r"0.9\linewidth",
                  r"\textbf{The $R^2$ landscape.} $R^2$ against Experiment~3 over TSC's ladder of $n$ and "
                  r"$\Lambda$, for each class and read-out. Outlined: cells within $0.005$ of the panel's maximum. "
                  r"Star: the located full-network fit (§4.2.2; TSC §3)."),
    "profiles": ("fig04_profiles", r"0.9\linewidth",
                 r"\textbf{Degree profiles by class and image type.} Mean mass at each image position, in the "
                 r"adjective's own ordering: Experiment~1's elicited prior, the literal listener, the tempered "
                 r"control, the full network and Experiment~3's response proportions, at each class's located "
                 r"full-network fit (§§4.2.2--4.2.4; TSC §§4--5)."),
    "antonyms": ("fig05_antonyms", r"0.9\linewidth",
                 r"\textbf{The antonym relation in Experiment~2.} Top: the summed mean truth judgements of a "
                 r"maximum adjective at position $k$ and its minimum antonym at $6-k$, against complementarity, "
                 r"with and without the participants who mark only the top image for minimum adjectives. Bottom: "
                 r"after that exclusion, minimum-adjective cuts against maximum-adjective cuts mapped by "
                 r"$k\mapsto7-k$ (§4.2.6; TSC §§8, 11)."),
}
NUMBER = {}      # figure number -> key, set per document from the order of its FIGURE markers

# Documents this script builds. The short version's captions are read from its own "**Fig. N.**" lines,
# since FIGURES' captions point to draft 2's sections; its title page carries the submission details.
DOCS = {
    "draft2": dict(source="../draft2.md", out="draft2", subtitle="Undergraduate thesis, Draft 2",
                   md_captions=False, titlepage_lines=None, contents_before="# 0. Introduction",
                   unlisted=(), appendices=()),
    # The short version's title page puts a left-aligned block of submission details under the author;
    # a linked contents page follows the acknowledgement, and the contribution statement follows the
    # reference list on a page of its own.
    "short": dict(source="../short_version.md", out="short_version", subtitle=None, md_captions=True,
                  # each figure stays beside the text that cites it where it fits, and never drifts
                  # past the end of its own subsection
                  placement="!htbp", float_barriers=True,
                  titlepage_lines=["Date: {date}", "Supervisor: Yasutada Sudo", "Word count: {word_count}",
                                   "Module code: PLIN0025"],
                  word_count="5937", contents_before="# 1. Introduction", unlisted=("# Acknowledgement",),
                  appendices=("../contribution_statement.md",),
                  title="A Predictive Coding Model of Scalar Resolution"),
}

# The technical supplement: docs/, one file per text cell of the former notebook, in its order.
SUPPLEMENT = ["tc1_scalar_inference", "tc2_bogacz_construction", "tc3_network", "tc4_evaluation",
              "tc4b_strong_lambda", "tc5_after_evaluation", "tc6_lambda_alpha_sweep", "appa_threshold",
              "appb_gain", "appc_utility_basis", "appd_exclusion", "appf_xiang", "appg_complexity",
              "references"]
DOCS["supplement"] = dict(sources=[f"../../docs/{name}.md" for name in SUPPLEMENT], out="technical_supplement",
                          subtitle="Technical supplement", title="A Predictive Coding Model of Scalar Resolution",
                          titlepage_lines=None)

ANCHOR = re.compile(r'<a id="([^"]+)" name="\1"></a>')


def prepare_supplement(paths):
    """docs/ as one Markdown document: headings shifted per file, anchors as identifiers, links internal."""
    parts = []
    for path in paths:
        with open(path, encoding="utf-8") as handle:
            lines = handle.read().split("\n")
        fence, levels = False, []
        for line in lines:                       # the file's heading levels, outside code blocks
            if line.startswith("```"):
                fence = not fence
            elif not fence and re.match(r"#{1,6} ", line):
                levels.append(len(line) - len(line.lstrip("#")))
        shift = (min(levels) - 1) if levels else 0
        fence, out = False, []
        for line in lines:
            if line.startswith("```"):
                fence = not fence
            elif not fence and re.match(r"#{1,6} ", line):
                level = len(line) - len(line.lstrip("#")) - shift
                text = line.lstrip("#").strip()
                ids = ANCHOR.findall(text)
                text = ANCHOR.sub("", text).strip()
                line = "#" * level + " " + text + (f" {{#{ids[0]}}}" if ids else "")
                out.extend(f"[]{{#{extra}}}" for extra in ids[1:])
            elif not fence:
                line = ANCHOR.sub(lambda m: f"[]{{#{m.group(1)}}}", line)
            out.append(line)
        parts.append("\n".join(out).strip("\n"))
    md = "\n\n```{=latex}\n\\clearpage\n```\n\n".join(parts)
    # links between the files ("tc3_network.md#tc3-7") point into the one document; a bare file link to
    # its first anchor (each file opens with its own)
    first = {}
    for name, part in zip(SUPPLEMENT, parts):
        found = re.search(r"\{#([^}]+)\}", part)
        first[name] = found.group(1) if found else name
    md = re.sub(r"\]\(([a-z0-9_]+)\.md#([^)\s]+)\)", r"](#\2)", md)
    md = re.sub(r"\]\(([a-z0-9_]+)\.md\)", lambda m: f"](#{first.get(m.group(1), m.group(1))})", md)
    md = re.sub(r"\bH([12])₀", lambda m: f"H{m.group(1)}\\textsubscript{{0}}", md)   # no U+2080 glyph in STIX
    # links to the repository's files work on GitHub, not in a PDF: their text only; and a file path in
    # code, which \texttt cannot break, as \path (xurl breaks it anywhere)
    md = re.sub(r"\[`([^`]+)`\]\(\.\./[^)\s]+\)", r"`\1`", md)
    md = re.sub(r"`((?:src|results|csrc|figures|tests|tools)/[^`\s]*)`", r"\\path{\1}", md)
    # the diagnostic plots, <img> in docs/ so that GitHub shows them, as figures (paths from docs/ to here)
    md = re.sub(r'<img src="\.\./(figures/diagnostics/[^"]+)"[^>]*>',
                lambda m: ("```{=latex}\n\\begin{center}\\includegraphics[width=\\linewidth]{../../"
                           + m.group(1) + "}\\end{center}\n```"), md)
    return "```{=latex}\n\\tableofcontents\n\\newpage\n```\n\n" + md


TITLE = ("Scalar Resolution under Local Computation: A Free-Energy Predictive-Coding Model "
         "of Implicature and Gradable Adjectives")

PREAMBLE = r"""
\usepackage{graphicx}
\usepackage{float}
\usepackage{caption}
\captionsetup{font=small,labelfont=bf,labelsep=period}
\usepackage{etoolbox}
\AtBeginEnvironment{longtable}{\small}
\setlength{\emergencystretch}{3em}
% unicode-math names the white square brackets \lBrack/\rBrack
\AtBeginDocument{\providecommand{\llbracket}{\lBrack}\providecommand{\rrbracket}{\rBrack}}
"""


# placeins: a \FloatBarrier at every \section and \subsection, so that no figure is set after the
# next heading (the subsection hook is the one the placeins documentation gives)
FLOAT_BARRIERS = r"""
\usepackage[section]{placeins}
\usepackage{needspace}
\makeatletter
\AtBeginDocument{\expandafter\renewcommand\expandafter\subsection\expandafter{\expandafter\@fb@secFB\subsection}}
\makeatother
"""


def figure_block(key, caption=None, placement="tbp"):
    name, width, default_caption = FIGURES[key]
    caption = caption or default_caption
    path = f"{FIGDIR}/{name}.pdf"
    missing = (r"\fbox{\parbox{0.85\linewidth}{\centering\vspace{1.5em}\small Figure not yet drawn: it needs "
               r"TSC's data. Run \texttt{python figures/make\_figures.py --only 4 5 10} "
               r"from the repository root.\vspace{1.5em}}}")
    return ("\n```{=latex}\n\\begin{figure}[" + placement + "]\n\\centering\n"
            f"\\IfFileExists{{{path}}}{{\\includegraphics[width={width}]{{{path}}}}}{{{missing}}}\n"
            f"\\caption{{{caption}}}\n\\label{{fig:{key}}}\n\\end{{figure}}\n```\n")


def md_caption(text):
    """A caption written in Markdown ("**bold**", "*italic*", "`code`", $math$) as LaTeX."""
    maths = []

    def hide(m):
        maths.append(m.group(0))
        return f"\x00{len(maths) - 1}\x00"
    text = re.sub(r"\$[^$]+\$", hide, text)            # math is left as it is
    text = re.sub(r"([&%#])", r"\\\1", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", text)
    text = re.sub(r"\*(.+?)\*", r"\\textit{\1}", text)
    text = re.sub(r"`([^`]+)`", r"\\texttt{\1}", text)
    return re.sub("\x00(\\d+)\x00", lambda m: maths[int(m.group(1))], text)


def prepare(md, doc):
    NUMBER.clear()
    NUMBER.update({i + 1: key for i, key in enumerate(re.findall(r"<!-- FIGURE (\w+) -->", md))})
    for heading in doc["unlisted"]:                 # kept out of the contents
        md = re.sub(rf"(?m)^{re.escape(heading)}[ \t]*$", heading + " {.unnumbered .unlisted}", md, count=1)
    if doc["contents_before"]:                       # a contents page of its own, linked to each heading
        md = re.sub(rf"(?m)^(?={re.escape(doc['contents_before'])})",
                    lambda m: "```{=latex}\n\\newpage\n\\tableofcontents\n\\newpage\n```\n\n", md, count=1)
    for path in doc["appendices"]:                   # each on a new page after the reference list
        with open(path, encoding="utf-8") as handle:
            md = md.rstrip("\n") + "\n\n```{=latex}\n\\newpage\n```\n\n" + handle.read()
    md = "\n".join(line for line in md.split("\n") if line.strip() != "---")
    # the image lines under each FIGURE marker are for viewing in Obsidian; the LaTeX figure replaces them
    md = re.sub(r"^!\[\[[^\]\n]+\.png(?:\|[^\]\n]*)?\]\][ \t]*\n?", "", md, flags=re.M)
    md = re.sub(r"\bH([12])₀", lambda m: f"H{m.group(1)}\\textsubscript{{0}}", md)   # no U+2080 glyph in STIX
    # draft2.md writes the semantic brackets as ⟦ ⟧ so that Obsidian's MathJax renders them (it has no
    # \llbracket); map them back to the macros, with a space only where a letter would otherwise join the name
    md = re.sub(r"[⟦⟧](?=([A-Za-z])?)",
                lambda m: {"⟦": r"\llbracket", "⟧": r"\rrbracket"}[m.group(0)] + (" " if m.group(1) else ""), md)
    captions = {}
    if doc["md_captions"]:
        # a "**Table N.** ..." line is the caption of the table below it; LaTeX supplies the number
        md = re.sub(r"^\*\*Table \d+\.\*\* ", "Table: ", md, flags=re.M)
    if doc.get("float_barriers"):
        # a short table is not broken across pages: a figure waiting to be set is not set while a
        # longtable runs, so a broken table can hold the figure back past the next heading
        md = re.sub(r"(?m)^Table: ", lambda m: "```{=latex}\n\\Needspace{14\\baselineskip}\n```\n\nTable: ", md)
        # a "**Fig. N.** ..." line after a FIGURE marker is that figure's caption
        def take(m):
            captions[m.group(1)] = md_caption(m.group(2).strip())
            return f"<!-- FIGURE {m.group(1)} -->\n"
        md = re.sub(r"<!-- FIGURE (\w+) -->\s*\n\*\*Fig\. \d+\.\*\* ([^\n]+)\n", take, md)
    md = re.sub(r"<!-- FIGURE (\w+) -->", lambda m: figure_block(m.group(1), captions.get(m.group(1)), doc.get("placement", "tbp")), md)
    # "Fig. 3a" -> Fig.~\ref{fig:plane}a ; the no-break space becomes ~ in LaTeX
    md = re.sub(r"\bFig\. (\d+)", lambda m: "Fig.\u00a0\\ref{fig:" + NUMBER[int(m.group(1))] + "}", md)
    return md


def title_date(doc, args):
    """The date line, preceded on the short version by the submission details (as raw LaTeX, via -V)."""
    if not doc["titlepage_lines"]:
        return ["-M", f"date={args.date or datetime.date.today().strftime('%-d %B %Y')}"]
    today = datetime.date.today()
    day = today.day
    suffix = "th" if 11 <= day % 100 <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(day % 10, "th")
    date = args.date or f"{today.strftime('%B')} {day}{suffix} {today.year}"      # "December 2nd 2026"
    lines = [line.format(date=date, word_count=args.word_count or doc["word_count"])
             for line in doc["titlepage_lines"]]
    block = r"\begin{tabular}{@{}l@{}}" + r"\\".join(lines) + r"\end{tabular}"   # left-aligned lines
    return ["-V", "date=" + block]


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-pdf", action="store_true")
    parser.add_argument("--engine", choices=("xelatex", "tectonic"), default=None,
                        help="TeX engine (default: xelatex if installed, else tectonic)")
    parser.add_argument("--date", default=None, help='date on the title page (default: today, e.g. "30 November 2026")')
    parser.add_argument("--author", default="Sicong Flora Gu", help="author line on the title page")
    parser.add_argument("--doc", choices=tuple(DOCS), default="draft2",
                        help="document to build: draft2, short or supplement (default: draft2)")
    parser.add_argument("--word-count", default=None, help="word count on the short version's title page")
    parser.add_argument("--papersize", choices=("a4", "letter"), default="a4",
                        help="page size (default: a4); letter writes <out>_lttrsize.tex and .pdf")
    args = parser.parse_args(argv)
    doc = DOCS[args.doc]
    out = doc["out"] + ("_lttrsize" if args.papersize == "letter" else "")
    os.chdir(HERE)
    if "sources" in doc:
        md = prepare_supplement(doc["sources"])
    else:
        with open(doc["source"], encoding="utf-8") as handle:
            md = prepare(handle.read(), doc)
    with open(f"_{out}.pandoc.md", "w", encoding="utf-8") as handle:
        handle.write(md)
    with open("_preamble.tex", "w", encoding="utf-8") as handle:
        handle.write(PREAMBLE + (FLOAT_BARRIERS if doc.get("float_barriers") else "")
                     + ("\\usepackage{xurl}\n" if "sources" in doc else ""))
    subprocess.run([
        "pandoc", f"_{out}.pandoc.md",
        "-f", "markdown+tex_math_single_backslash+raw_attribute+raw_tex+autolink_bare_uris-implicit_figures",
        "-t", "latex", "--standalone", "-o", f"{out}.tex",
        "--pdf-engine=xelatex",
        "-V", "documentclass=article", "-V", f"papersize={args.papersize}", "-V", "fontsize=11pt",
        "-V", "geometry:margin=2.5cm", "-V", "linestretch=1.15",
        "-V", "mainfont=STIXGeneral", "-V", "mathfont=STIX Two Math",
        "-V", "colorlinks=true", "-V", "linkcolor=black", "-V", "urlcolor=blue",
        "-H", "_preamble.tex",
        # title page: article's `titlepage` option puts \maketitle on a page of its own
        "-V", "classoption=titlepage",
        "-M", f"title={doc.get('title', TITLE)}",
    ] + (["-M", f"subtitle={doc['subtitle']}"] if doc["subtitle"] else [])
      + (["-M", f"author={args.author}"] if args.author else [])
      + title_date(doc, args), check=True)
    os.remove(f"_{out}.pandoc.md")
    os.remove("_preamble.tex")
    print(f"wrote {out}.tex")
    if not args.no_pdf:
        engine = args.engine or ("xelatex" if shutil.which("xelatex") else "tectonic")
        if engine == "xelatex":
            runs = [["xelatex", "-interaction=nonstopmode", "-halt-on-error", f"{out}.tex"]] * 2  # twice, so references resolve
        else:
            runs = [["tectonic", "--keep-logs", f"{out}.tex"]]    # tectonic reruns until references resolve
        for command in runs:
            result = subprocess.run(command, capture_output=True, text=True)
            if result.returncode:
                sys.stdout.write((result.stdout + result.stderr)[-4000:])
                sys.exit(f"{engine} failed; see {out}.log")
        print(f"wrote {out}.pdf ({engine})")


if __name__ == "__main__":
    main()
