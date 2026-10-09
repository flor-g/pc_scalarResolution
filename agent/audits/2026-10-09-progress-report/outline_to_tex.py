"""The progress report: thesis_outline/integrated_outline.md as a LaTeX file and a PDF.

Usage, from the repository root:
    .venv/bin/python agent/audits/2026-10-09-progress-report/outline_to_tex.py check
        validates the deletion rules against the outline and prints what each rule removes
    .venv/bin/python agent/audits/2026-10-09-progress-report/outline_to_tex.py build TECTONIC [CACHE]
        measures the tables, writes thesis_outline/progress_report/integrated_outline.tex and
        compiles the file with the tectonic binary at TECTONIC (offline, from the cache at CACHE)

The outline is read and never written. The report differs from the outline only by the deletions
listed in DELETIONS; each anchor must occur exactly once in the outline.

Format (the user, 2026-10-09): A4, margins of 1 inch, line spacing 1.3, paragraphs 1.5 lines
apart, Arial, tables no wider than the text, footnotes at the foot of the page.
"""
import json
import os
import re
import subprocess
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = "thesis_outline/integrated_outline.md"
OUT_DIR = "thesis_outline/progress_report"
NAME = "integrated_outline"
WIDTHS = os.path.join(HERE, "table_measurements.json")

# ---------------------------------------------------------------------------------------------
# 1. Deletions. (identifier, kind, anchor); kind "text" removes the anchor, kind "regex" removes
#    every match and states the number of matches expected.
# ---------------------------------------------------------------------------------------------
DELETIONS = [
    ("D1 the paragraph on the documents that the outline consolidates", "text",
     "This document consolidates `background_sections.md` and `sections_3-6.md`. It incorporates "
     "the current decisions recorded in `revisions.md` but excludes revision history, internal "
     "task identifiers, and superseded drafting notes. The reference list at the end of this "
     "document is the paper's only bibliography (moved from `background_sections.md` on "
     "2026-09-27).\n\n"),
    ("D2 the record of when the word table was derived", "text",
     " Re-derived on 2026-10-09 (`revision 2.md` §22.58; the method is that of §§17.54–17.55)."),
    ("D3 the pointer to agent.md", "text", " (`agent/agent.md` §1, coupling 11)"),
    ("D4 the record of the move of the reference list", "text",
     " *Moved here from `background_sections.md` on 2026-09-27 at the user's instruction, "
     "unchanged apart from this paragraph.*"),
    ("D5 the editing note on two divergences of style", "text",
     " *Two divergences left standing, both wanting one pass across all\nthree: Friston is "
     "\"Friston, K.\" for 2005 and \"Friston, K. J.\" for 2007-2010, and the notebooks set\n"
     "page ranges with en dashes where this list uses hyphens.*"),
    ("D6 the editing notes in square brackets on six reference entries", "regex",
     (r" \*\*\[[^\n]*?\]\*\*$", 6)),
    ("D7 the note on the entry dropped with a revision", "text",
     "\n**Dropped with this revision:** Cover & Thomas (2006), which supported the "
     "KL-versus-communicative-utility discussion cut from §2.3.\n"),
]
# No term of this list may occur in the .tex file.
FORBIDDEN = ["the user", "revisions", "revision 2", "revision history", "this revision", ".md",
             "agent/", "2026-", "verify", "held copy", "Dropped with", "Moved here", "Re-derived"]


def apply_deletions(text, report=False):
    for identifier, kind, anchor in DELETIONS:
        if kind == "text":
            count = text.count(anchor)
            assert count == 1, (identifier, count)
            if report:
                print(f"{identifier}\n    removes: {anchor.strip()!r}\n")
            text = text.replace(anchor, "")
        else:
            pattern, expected = anchor
            found = re.findall(pattern, text, flags=re.M)
            assert len(found) == expected, (identifier, len(found))
            if report:
                print(identifier)
                for item in found:
                    print(f"    removes: {item.strip()!r}")
                print()
            text = re.sub(pattern, "", text, flags=re.M)
    return text


# ---------------------------------------------------------------------------------------------
# 2. Inline conversion.
# ---------------------------------------------------------------------------------------------
PUA = 0xE000                      # protected spans are single private-use characters
ESCAPES = {"&": r"\&", "%": r"\%", "#": r"\#", "_": r"\_", "$": r"\$", "{": r"\{", "}": r"\}",
           "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}
SYMBOLS = {"⟨": r"$\langle$", "⟩": r"$\rangle$", "↦": r"$\mapsto$"}
LEFTOVER_STARS = []
QUOTE_WARNINGS = []


def escape(text):
    return "".join(ESCAPES.get(ch, ch) for ch in text)


class Inline:
    def __init__(self, footnotes):
        self.footnotes = footnotes
        self.used = []

    def convert(self, text):
        store = []

        def keep(tex):
            store.append(tex)
            return chr(PUA + len(store) - 1)

        def footnote(match):
            key = match.group(1)
            self.used.append(key)
            return keep(r"\footnote{" + self.convert(self.footnotes[key]) + "}")

        assert "\\[" not in text and "\\]" not in text, text[:80]
        text = re.sub(r"\\\((.*?)\\\)", lambda m: keep(r"\(" + m.group(1) + r"\)"), text)
        assert "\\" not in text, text[:120]
        text = re.sub(r"`([^`]+)`", lambda m: keep(r"\texttt{" + escape(m.group(1)) + "}"), text)
        text = re.sub(r"\[\^([^\]]+)\]", footnote, text)
        text = re.sub(r"https?://[^\s*]+[^\s*.,;)\]]",
                      lambda m: keep(r"\url{" + m.group(0) + "}"), text)
        text = self.quotes(text)
        text = self.emphasis(text)
        # two footnote marks in a row are separated by a raised comma
        text = re.sub(r"(?<=\})(?=\\footnote\{)", "", text)
        return self.restore(text, store)

    @staticmethod
    def restore(text, store):
        out = []
        previous_footnote = False
        for ch in text:
            index = ord(ch) - PUA
            if 0 <= index < len(store):
                piece = store[index]
                if piece.startswith(r"\footnote{") and previous_footnote:
                    out.append(r"\textsuperscript{,}")
                previous_footnote = piece.startswith(r"\footnote{")
                out.append(piece)
            else:
                previous_footnote = False
                out.append(ch)
        return "".join(out)

    @staticmethod
    def quotes(text):
        out = []
        opened = 0
        for i, ch in enumerate(text):
            if ch != '"':
                out.append(ch)
                continue
            j = i - 1
            while j >= 0 and text[j] == "*":
                j -= 1
            before = text[j] if j >= 0 else " "
            if before.isspace() or before in "([{—–-/⟨":
                out.append("\u201c")
                opened += 1
            else:
                out.append("\u201d")
                opened -= 1
        if opened != 0:
            QUOTE_WARNINGS.append(text[:100])
        return "".join(out)

    @staticmethod
    def emphasis(text):
        """CommonMark's delimiter algorithm for runs of '*', with nesting."""
        def is_punct(ch):
            return unicodedata.category(ch)[0] in "PS" and not (PUA <= ord(ch) < PUA + 6400)

        nodes = []                                   # str, or [count, can_open, can_close]
        i = 0
        for match in re.finditer(r"\*+", text):
            if match.start() > i:
                nodes.append(text[i:match.start()])
            before = text[match.start() - 1] if match.start() > 0 else " "
            after = text[match.end()] if match.end() < len(text) else " "
            left = (not after.isspace()) and (not is_punct(after) or before.isspace()
                                              or is_punct(before))
            right = (not before.isspace()) and (not is_punct(before) or after.isspace()
                                                or is_punct(after))
            nodes.append([len(match.group(0)), left, right])
            i = match.end()
        if i < len(text):
            nodes.append(text[i:])

        position = 0
        while position < len(nodes):
            closer = nodes[position]
            if not (isinstance(closer, list) and closer[2] and closer[0] > 0):
                position += 1
                continue
            found = None
            for back in range(position - 1, -1, -1):
                opener = nodes[back]
                if isinstance(opener, list) and opener[1] and opener[0] > 0:
                    odd = ((opener[2] or closer[1]) and (opener[0] + closer[0]) % 3 == 0
                           and not (opener[0] % 3 == 0 and closer[0] % 3 == 0))
                    if not odd:
                        found = back
                        break
            if found is None:
                position += 1
                continue
            opener = nodes[found]
            use = 2 if opener[0] >= 2 and closer[0] >= 2 else 1
            inner = "".join("*" * node[0] if isinstance(node, list) else node
                            for node in nodes[found + 1:position])
            wrapped = (r"\textbf{" if use == 2 else r"\emph{") + inner + "}"
            opener[0] -= use
            closer[0] -= use
            nodes[found + 1:position] = [wrapped]
            position = found + 2
            if opener[0] == 0:
                del nodes[found]
                position -= 1
            if closer[0] == 0:
                del nodes[position]
        out = []
        for node in nodes:
            if isinstance(node, list):
                if node[0]:
                    LEFTOVER_STARS.append(text[:90])
                out.append("*" * node[0])
            else:
                out.append(node)
        return Inline.finish("".join(out))

    @staticmethod
    def finish(text):
        """Escapes of the plain text. The commands written by `emphasis` are kept."""
        pieces = re.split(r"(\\textbf\{|\\emph\{|\})", text)
        out = []
        for piece in pieces:
            if piece in (r"\textbf{", r"\emph{", "}"):
                out.append(piece)
            else:
                piece = "".join(ESCAPES.get(ch, ch) for ch in piece)
                for symbol, tex in SYMBOLS.items():
                    piece = piece.replace(symbol, tex)
                out.append(piece)
        return "".join(out)


def pdf_string(text):
    """A heading without mathematics, for the PDF outline."""
    greek = {r"\Lambda": "Λ", r"\theta": "θ", r"\alpha": "α"}
    def plain(match):
        body = match.group(1)
        for macro, ch in greek.items():
            body = body.replace(macro, ch)
        return re.sub(r"\\[A-Za-z]+|[{}\\]", "", body)
    return re.sub(r"\\\((.*?)\\\)", plain, text).replace("*", "")


# ---------------------------------------------------------------------------------------------
# 3. Tables.
# ---------------------------------------------------------------------------------------------
BULLETS = [r"\textbullet", r"\textendash", r"\textperiodcentered"]   # by depth of bullets
TEXT_WIDTH = 452.9                        # A4 less two margins of 1 inch, in TeX points
SIZES = [("small", r"\small", 5.0), ("footnotesize", r"\footnotesize", 4.0),
         ("scriptsize", r"\scriptsize", 3.0), ("seven", r"\fontsize{7}{8.6}\selectfont", 2.5),
         ("tiny", r"\tiny", 2.0)]


def split_row(line):
    line = line.strip()
    assert line.startswith("|") and line.endswith("|"), line[:60]
    cells, depth, current = [], 0, []
    body = line[1:-1]
    i = 0
    while i < len(body):
        if body.startswith("\\(", i):
            depth += 1
        elif body.startswith("\\)", i):
            depth -= 1
        if body[i] == "|" and depth == 0:
            cells.append("".join(current).strip())
            current = []
        else:
            current.append(body[i])
        i += 1
    cells.append("".join(current).strip())
    return cells


def parse_table(lines):
    rows = [split_row(line) for line in lines]
    rule = rows[1]
    assert all(re.fullmatch(r":?-+:?", cell) for cell in rule), rule
    align = ["r" if cell.endswith(":") and not cell.startswith(":") else
             "c" if cell.endswith(":") else "l" for cell in rule]
    body = [rows[0]] + rows[2:]
    assert all(len(row) == len(align) for row in body), [len(row) for row in body]
    return align, body


def table_cells(table, inline):
    align, rows = table
    cells = []
    for r, row in enumerate(rows):
        converted = [inline.convert(cell) for cell in row]
        if r == 0:
            converted = [r"\textbf{" + cell + "}" if cell else "" for cell in converted]
        cells.append(converted)
    return cells


def layout(measure, columns):
    """The first size at which every column holds its widest unbreakable piece; the widths."""
    for name, command, sep in SIZES:
        natural = [measure[name][c][0] + 1.0 for c in range(columns)]
        least = [measure[name][c][1] + 1.0 for c in range(columns)]
        room = TEXT_WIDTH - 2 * sep * columns - 1.0
        if sum(least) > room:
            continue
        if sum(natural) <= room:
            return command, sep, natural
        spare = room - sum(least)
        cap = 1.2 * room / columns
        weight = [min(natural[c] - least[c], cap) for c in range(columns)]
        total = sum(weight) or 1.0
        return command, sep, [least[c] + spare * weight[c] / total for c in range(columns)]
    raise AssertionError("a table does not fit at the smallest size")


def render_table(index, table, cells, measurements):
    align, _ = table
    columns = len(align)
    command, sep, widths = layout(measurements[str(index)], columns)
    ragged = {"l": r"\raggedright", "r": r"\raggedleft", "c": r"\centering"}
    spec = "".join(r">{%s\arraybackslash}p{%.2fpt}" % (ragged[a], w) for a, w in zip(align, widths))
    wrapped = any(w < measurements[str(index)][name][c][0] for c, w in enumerate(widths)
                  for name, size, _ in SIZES if size == command)
    out = ["", r"\begingroup", r"\linespread{1.05}" + command,
           r"\setlength{\tabcolsep}{%.1fpt}" % sep, r"\begin{longtable}{" + spec + "}", r"\toprule"]
    for r, row in enumerate(cells):
        out.append("{}" + " & ".join(row) + r" \tabularnewline")
        if r == 0:
            out += [r"\midrule", r"\endhead"]
        elif wrapped and r < len(cells) - 1:
            out.append(r"\addlinespace[4pt]")
    out += [r"\bottomrule", r"\end{longtable}", r"\endgroup"]
    return "\n".join(out)


# ---------------------------------------------------------------------------------------------
# 4. Blocks.
# ---------------------------------------------------------------------------------------------
def convert(text, measurements=None):
    """Returns the body of the document, and the tables as (parsed table, converted cells)."""
    lines = text.split("\n")
    footnotes = {}
    for line in lines:
        match = re.match(r"\[\^([^\]]+)\]:\s*(.*)", line)
        if match:
            assert match.group(1) not in footnotes
            assert "[^" not in match.group(2)
            footnotes[match.group(1)] = match.group(2)
    inline = Inline(footnotes)

    out, stack, tables = [], [], []       # stack: (marker indent, kind)
    state = {"break": False, "references": False, "title": None}

    def close_to(indent):
        """Closes every list whose marker lies at or to the right of `indent`."""
        while stack and stack[-1][0] >= indent:
            stack.pop()
            out.append(r"\end{itemize}")

    def paragraph_break():
        if state["break"]:
            out.append("")
        state["break"] = False

    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        stripped = line.strip()
        indent = len(line) - len(line.lstrip())
        if not stripped:
            state["break"] = True
            i += 1
            continue
        if re.match(r"\[\^[^\]]+\]:", line) or stripped == "---":
            state["break"] = True
            i += 1
            continue
        heading = re.match(r"(#{1,3}) (.*)", line)
        if heading:
            close_to(0)
            level, title = len(heading.group(1)), heading.group(2)
            out.append("")
            if state["title"] is None:
                state["title"] = title
                out.append(r"\begin{center}{\LARGE\bfseries " + inline.convert(title)
                           + r"\par}\end{center}")
                out.append(r"{\setlength{\parskip}{0pt}\linespread{1.15}\selectfont"
                           r"\tableofcontents}")
                out.append(r"\clearpage")
            else:
                command = {1: r"\section", 2: r"\subsection", 3: r"\subsubsection"}[level]
                tex = inline.convert(title)
                if r"\(" in tex:
                    tex = re.sub(r"\\\(.*?\\\)", lambda m: r"\texorpdfstring{" + m.group(0) + "}{"
                                 + pdf_string(m.group(0)) + "}", tex)
                out.append(command + "{" + tex + "}")
                state["references"] = title == "Reference list"
            state["break"] = True
            i += 1
            continue
        item = re.match(r"(\s*)([-*]|\d+\.) (.*)", line)
        if item:
            kind = "ul" if item.group(2) in "-*" else "ol"
            while stack and stack[-1][0] > indent:
                stack.pop()
                out.append(r"\end{itemize}")
            if stack and stack[-1][0] == indent and stack[-1][1] != kind:
                close_to(indent)
            if not (stack and stack[-1][0] == indent):
                stack.append((indent, kind))
                depth = sum(1 for _, k in stack if k == "ul")
                out.append(r"\begin{itemize}" + ("[ordered]" if kind == "ol"
                                                 else "[label=%s]" % BULLETS[depth - 1]))
            label = "" if kind == "ul" else "[" + item.group(2) + "]"
            out.append(r"\item" + label + r"\relax " + inline.convert(item.group(3)))
            state["break"] = False
            i += 1
            continue
        if indent == 0:
            close_to(0)
        else:
            close_to(indent)
        if stripped.startswith("|"):
            block = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                block.append(lines[i])
                i += 1
            table = parse_table(block)
            cells = table_cells(table, inline)
            tables.append((table, cells))
            if measurements is not None:
                out.append(render_table(len(tables) - 1, table, cells, measurements))
            state["break"] = True
            continue
        if stripped == "\\[":
            block = []
            i += 1
            while lines[i].strip() != "\\]":
                block.append(lines[i].strip())
                i += 1
            i += 1
            out.append("\\[\n" + "\n".join(block) + "\n\\]")
            state["break"] = False
            continue
        paragraph_break()
        tex = inline.convert(stripped)
        if state["references"] and indent == 0 and not stripped.startswith("**Scope"):
            tex = r"\hangindent=1.5em\hangafter=1\relax " + tex
        out.append(tex)
        i += 1
    close_to(0)

    unused = set(footnotes) - set(inline.used)
    assert not unused and len(inline.used) == len(footnotes), (unused, len(inline.used))
    return "\n".join(out), tables


# ---------------------------------------------------------------------------------------------
# 5. The preamble.
# ---------------------------------------------------------------------------------------------
PREAMBLE = r"""\documentclass[11pt,a4paper]{article}
\usepackage[a4paper,margin=1in]{geometry}
\usepackage{amsmath,amssymb}
\usepackage{fontspec}
\setmainfont{Arial}
\setsansfont{Arial}
\setmonofont[Scale=MatchLowercase,BoldFont={Andale Mono},ItalicFont={Andale Mono},BoldItalicFont={Andale Mono}]{Andale Mono}
\usepackage{array,longtable,booktabs,enumitem,etoolbox,url,titlesec}
\usepackage[hidelinks,hyperfootnotes=false,bookmarksnumbered=false]{hyperref}
\urlstyle{same}
\renewcommand{\UrlBigBreaks}{}
\titleformat*{\section}{\normalfont\Large\bfseries\raggedright}
\titleformat*{\subsection}{\normalfont\large\bfseries\raggedright}
\titleformat*{\subsubsection}{\normalfont\normalsize\bfseries\raggedright}
\titlespacing*{\section}{0pt}{16pt plus 4pt minus 2pt}{2pt}
\titlespacing*{\subsection}{0pt}{12pt plus 3pt minus 2pt}{0pt}
\titlespacing*{\subsubsection}{0pt}{8pt plus 2pt minus 1pt}{0pt}

% Computer Modern is used only for the symbols that Arial lacks, at three design sizes.
\DeclareFontFamily{OT1}{cmr}{\hyphenchar\font45 }
\DeclareFontShape{OT1}{cmr}{m}{n}{<-7>cmr6<7-9.5>cmr8<9.5->cmr10}{}
\DeclareFontFamily{OML}{cmm}{\skewchar\font127 }
\DeclareFontShape{OML}{cmm}{m}{it}{<-7>cmmi6<7-9.5>cmmi8<9.5->cmmi10}{}
\DeclareFontFamily{OMS}{cmsy}{\skewchar\font48 }
\DeclareFontShape{OMS}{cmsy}{m}{n}{<-9.5>cmsy8<9.5->cmsy10}{}
\DeclareFontFamily{OMX}{cmex}{}
\DeclareFontShape{OMX}{cmex}{m}{n}{<->cmex10}{}
\DeclareFontFamily{U}{msa}{}\DeclareFontShape{U}{msa}{m}{n}{<->msam10}{}
\DeclareFontFamily{U}{msb}{}\DeclareFontShape{U}{msb}{m}{n}{<->msbm10}{}

% Arial in mathematics: Latin and Greek letters, digits and the common signs.
\DeclareSymbolFont{arialit}{TU}{\rmdefault}{m}{it}
\makeatletter
\AtBeginDocument{%
  \count@=`a \loop\Umathcode\count@="7 \symarialit \count@ \ifnum\count@<`z \advance\count@ 1 \repeat
  \count@=`A \loop\Umathcode\count@="7 \symarialit \count@ \ifnum\count@<`Z \advance\count@ 1 \repeat
  \count@=`0 \loop\Umathcode\count@="7 \symoperators \count@ \ifnum\count@<`9 \advance\count@ 1 \repeat
  \def\do#1#2{\Umathchardef#1="0 \symarialit #2\relax}%
  \do\alpha{"03B1}\do\beta{"03B2}\do\varepsilon{"03B5}\do\zeta{"03B6}\do\theta{"03B8}%
  \do\kappa{"03BA}\do\lambda{"03BB}\do\mu{"03BC}\do\pi{"03C0}\do\sigma{"03C3}\do\tau{"03C4}%
  \do\varphi{"03C6}\do\phi{"03D5}\do\chi{"03C7}%
  \def\do#1#2{\Umathchardef#1="7 \symoperators #2\relax}%
  \do\Lambda{"039B}\do\Delta{"0394}\do\Sigma{"03A3}%
  \Umathchardef\ell="0 \symoperators "2113\relax
  \Umathcode`+="2 \symoperators `+ \Umathcode`-="2 \symoperators "2212
  \Umathcode`=="3 \symoperators `= \Umathcode`<="3 \symoperators `< \Umathcode`>="3 \symoperators `>
  \Umathcode`,="6 \symoperators `, \Umathcode`;="6 \symoperators `; \Umathcode`.="0 \symoperators `.
  \Umathcode`:="3 \symoperators `: \Umathcode`/="0 \symoperators `/
  \Umathcode`(="4 \symoperators `( \Umathcode`)="5 \symoperators `)
  \Umathcode`[="4 \symoperators `[ \Umathcode`]="5 \symoperators `]
}
\providecommand{\llbracket}{[\![}
\providecommand{\rrbracket}{]\!]}

% Line spacing 1.3; paragraphs 1.5 lines apart (half a line of space between paragraphs).
\linespread{1.3}
\setlength{\parindent}{0pt}
\setlength{\parskip}{8.84pt}          % 0.5 x (1.3 x 13.6pt)
\frenchspacing
\emergencystretch=2em
\setlist{topsep=0pt,partopsep=0pt,parsep=\parskip,itemsep=0pt,leftmargin=1.5em}
\SetEnumitemKey{ordered}{leftmargin=2.1em,labelwidth=1.6em,labelsep=0.5em,align=right}
\patchcmd{\@footnotetext}{\footnotesize}{\linespread{1.1}\footnotesize}{}{\errmessage{footnote patch}}
\setlength{\footnotesep}{10pt}
\setlength{\skip\footins}{14pt plus 4pt minus 2pt}
\interfootnotelinepenalty=100
\makeatother
\setlength{\LTpre}{8pt}
\setlength{\LTpost}{6pt}
\setcounter{secnumdepth}{0}
\setcounter{tocdepth}{2}
\renewcommand{\arraystretch}{1.15}
"""

MEASURE = r"""
\makeatletter
\newdimen\natw \newdimen\minw
\def\M#1#2#3#4#5#6{\begingroup #5\relax
  \setbox0\hbox{#6}\natw=\wd0
  \setbox2\vbox{\hsize=1sp \parindent=0pt \parskip=0pt \leftskip=0pt \rightskip=0pt plus 1fil
    \parfillskip=0pt \hyphenpenalty=10000 \exhyphenpenalty=10000 \pretolerance=-1
    \tolerance=10000 \hbadness=10000 \hfuzz=\maxdimen \vbadness=10000
    \leavevmode #6\par \global\minw=0pt
    \loop \setbox4\lastbox \ifhbox4
      \setbox6\hbox{\unhbox4 \unskip}\ifdim\wd6>\minw \global\minw=\wd6 \fi
      \unskip\unpenalty
    \repeat}%
  \typeout{MEAS #1 #2 #3 #4 \the\natw\space\the\minw}\endgroup}
\makeatother
"""


def run_tectonic(tectonic, cache, directory, name):
    env = dict(os.environ)
    command = [tectonic, "--keep-logs", name + ".tex"]
    if cache:
        env["TECTONIC_CACHE_DIR"] = cache
        command.insert(1, "-C")
    done = subprocess.run(command, cwd=directory, env=env, capture_output=True, text=True)
    return done.returncode, done.stdout + done.stderr


def measure_tables(tables, tectonic, cache, scratch):
    body = []
    for t, (table, cells) in enumerate(tables):
        for size, command, _ in SIZES:
            for r, row in enumerate(cells):
                for c, cell in enumerate(row):
                    body.append(r"\M{%d}{%s}{%d}{%d}{\linespread{1.05}%s}{%s}"
                                % (t, size, c, r, command, cell))
    os.makedirs(scratch, exist_ok=True)
    with open(os.path.join(scratch, "measure.tex"), "w") as handle:
        handle.write(PREAMBLE + MEASURE + "\\begin{document}\n" + "\n".join(body)
                     + "\nmeasured\n\\end{document}\n")
    code, log = run_tectonic(tectonic, cache, scratch, "measure")
    assert code == 0, log[-3000:]
    result = {}
    text = open(os.path.join(scratch, "measure.log")).read()
    found = re.findall(r"^MEAS (\d+) (\w+) (\d+) (\d+) ([\d.]+)pt ([\d.]+)pt$", text, flags=re.M)
    assert len(found) == len(body), (len(found), len(body))
    for t, size, c, r, natural, least in found:
        column = result.setdefault(t, {}).setdefault(size, {}).setdefault(int(c), [0.0, 0.0])
        column[0] = max(column[0], float(natural))
        column[1] = max(column[1], float(least))
    return {t: {size: [columns[c] for c in sorted(columns)] for size, columns in sizes.items()}
            for t, sizes in result.items()}


def main():
    mode = sys.argv[1]
    source = open(SOURCE).read()
    text = apply_deletions(source, report=(mode == "check"))
    if mode == "check":
        _, tables = convert(text)
        print(f"deletions valid; {len(tables)} tables; "
              f"{len(source.split())} -> {len(text.split())} whitespace-separated tokens")
        return
    tectonic = sys.argv[2]
    cache = sys.argv[3] if len(sys.argv) > 3 else None
    scratch = os.environ.get("REPORT_SCRATCH", os.path.join(OUT_DIR, "build"))
    _, tables = convert(text)
    measurements = measure_tables(tables, tectonic, cache, scratch)
    json.dump(measurements, open(WIDTHS, "w"), indent=1, sort_keys=True)
    body, _ = convert(text, measurements)
    document = PREAMBLE + "\\begin{document}\n" + body + "\n\\end{document}\n"
    for term in FORBIDDEN:
        assert term not in document, (term, document[max(0, document.index(term) - 80):
                                                     document.index(term) + 80])
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, NAME + ".tex"), "w") as handle:
        handle.write(document)
    code, log = run_tectonic(tectonic, cache, OUT_DIR, NAME)
    print("\n".join(line for line in log.split("\n")
                    if not line.startswith("warning: accessing absolute path")))
    print("leftover asterisks:", len(LEFTOVER_STARS))
    for item in LEFTOVER_STARS:
        print("   ", item)
    print("unbalanced quotation marks:", len(QUOTE_WARNINGS))
    for item in QUOTE_WARNINGS:
        print("   ", item)
    assert code == 0


if __name__ == "__main__":
    main()
