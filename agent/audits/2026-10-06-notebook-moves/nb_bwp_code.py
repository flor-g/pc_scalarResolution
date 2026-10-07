"""Comments, docstrings and printed strings of the code cells aligned with "base world prior" / ell_0
(revision 2 §22.20). Identifiers and dictionary keys are not touched. Dry by default (prints every
changed token); --write FILE applies to FILE (a scratch copy, which is then run)."""
import sys, re, io, tokenize, json
import nbformat
SRC = "main.ipynb"
nb = nbformat.read(SRC, as_version=4)
HEADERS = {"prior": "p_0", "E[s] prior": "E[s] p_0", "prior mode s": "ell_0 mode s", "q_lit-prior": "q_lit-p_0", "model-prior": "model-p_0", "data-prior": "data-p_0"}
KEEP = [r"base world priors?", r"terminating prior", r"[Ee]licited priors?", r"keeps no\s+prior\s+of its own", r"prior over utterances"]
EXPLICIT = {   # cell -> list of (was, now) applied to free text before the default rule
 5: [("Base world log-prior ell_0", "Log of the base world prior, ell_0"), ("utility state at its\n        # own prior mean", "utility state at the\n        # mean of its terminating prior"),
     ("the prior times the soft semantic mask", "the base world prior times the soft semantic mask"), ("bimodal prior mass", "bimodal mass of the base world prior"), ("couples to the NET of prior", "couples to the NET of ell_0")],
 7: [("the shift's sign is prior-dependent", "the shift's sign is ell_0-dependent"), ("depends on the prior the model is run against", "depends on the base world prior the model is run against")],
 9: [("# === is it the prior or the raised Lambda?", "# === is it ell_0 or the raised Lambda?"), ("the difference is the prior's (Text cell 4 Part C)", "the difference is ell_0's (Text cell 4 Part C)"),
     ("it carries 95.7% of its prior mass in the", "it carries 95.7% of its mass in the"), ("pressure in: the prior already puts", "pressure in: the base world prior already puts")],
 11: [("x below the prior it anchors.", "x below ell_0 in norm."), ("x the prior it anchors.", "x the norm of ell_0.")],
 13: [("Sweep prior concentration against", "Sweep the concentration of the base world prior against"), ("prior concentration $\\\\alpha$", "concentration $\\\\alpha$ of the base world prior"),
      ("exceeds the log-prior gap between", "exceeds the gap in ell_0 between"), ("so the diagonal is the prior gap and nothing else", "so the diagonal is the gap in ell_0 and nothing else"),
      ("dominated by the prior's tilt", "dominated by the tilt of ell_0"), ("a fraction of the prior's own total", "a fraction of the base world prior's own total"), ("What fails first is not the prior but", "What fails first is not the base world prior but"), ("ell_0 - phi_L, the prior restricted by the", "ell_0 - phi_L, the base world prior restricted by the"), ("(D collapses as the prior sharpens", "(D collapses as the base world prior sharpens")],
 21: [("the whole of the difference is the sign the prior carries", "the whole of the difference is the sign ell_0 carries")],
 23: [("gives every item the same prior,", "gives every item the same base world prior,"), ("the movement from the prior.", "the movement from the base world prior."),
      ("The five-position prior an item is run on", "The five-position base world prior an item is run on"), ("its prior on partition R1", "its base world prior on partition R1"),
      ("Experiment 1's prior times Experiment 2's mean", "Experiment 1's elicited prior times Experiment 2's mean"), ("the minimum item's prior is the maximum item's", "the minimum item's elicited prior is the maximum item's"),
      ("with every item on one prior, uniform", "with every item on one base world prior, uniform"), ("A control on the prior, which", "A control on the base world prior, which"),
      ("every item given the same prior, uniform", "every item given the same base world prior, uniform"), ("Under this prior a class's items", "Under this base world prior a class's items"),
      ("under each prior, over", "under each base world prior, over"), ("located again under the uniform prior,", "located again under the uniform base world prior,"),
      ("Movement from the uniform prior,", "Movement from the uniform base world prior,"), ("f\"   prior mean {", "f\"   elicited prior mean {"),
      ("The smoothed priors of the", "The smoothed elicited priors of the"), ("(the prior their paper reports)", "(the elicited prior their paper reports)"),
      ("displacement from the prior. Reported", "displacement from the elicited prior. Reported"),
      # row labels that are printed: the level and source names, not the data key ["prior"]
      ('("prior", "q_lit", "tempered", "model", "data")', '("p_0", "q_lit", "tempered", "model", "data")'),
      ('profiles = {"prior": item["prior"], "data": item["data"]}', 'profiles = {"p_0": item["prior"], "data": item["data"]}'),
      ('for source in ("prior", "data", "q_lit", "model"):', 'for source in ("p_0", "data", "q_lit", "model"):'),
      ('xiang_items[k]["prior"] if source == "prior" else', 'xiang_items[k]["prior"] if source == "p_0" else')],
}
CELL23_DEFAULT_OFF = True
def default_rule(text):
    """Free text: every remaining whole-word 'prior(s)' that refers to p_0 gets the coined term; bare 'the prior' becomes ell_0."""
    holes = []
    def protect(m): holes.append(m.group(0)); return f"\x00{len(holes) - 1}\x00"
    for k in KEEP: text = re.sub(k, protect, text)
    text = re.sub(r"\bbase(\s+)priors?\b", lambda m: m.group(0).replace("base", "base world"), text)
    text = re.sub(r"(?<!base )\bworld(\s+)prior\b", lambda m: "base world" + m.group(1) + "prior", text)
    for k in [r"base world priors?"]: text = re.sub(k, protect, text)
    text = re.sub(r"\b([Tt])he(\s+)prior's\b", lambda m: "ell_0's", text)
    text = re.sub(r"\b([Tt])he(\s+)prior\b(?!\s+(mass|family|concentration))", lambda m: "ell_0", text)
    text = re.sub(r"\b([Pp])rior(s?)\b", lambda m: ("Base" if m.group(1) == "P" else "base") + " world prior" + m.group(2), text)
    return re.sub("\x00(\\d+)\x00", lambda m: holes[int(m.group(1))], text)
def fix_string(tok, cell):
    """A STRING token: header labels inside {'...':<N}; free text outside braces."""
    if re.fullmatch(r"""[rbfRBF]*["']priors?["']""", tok): return tok
    is_f = bool(re.match(r"[rbRB]*[fF]", tok))
    if not is_f: return default_rule(tok) if not (cell == 23 and CELL23_DEFAULT_OFF) else tok
    out, depth, i, lit = [], 0, 0, []
    while i < len(tok):
        ch = tok[i]
        if depth == 0 and tok[i:i+2] in ("{{", "}}"): lit.append(tok[i:i+2]); i += 2; continue
        if ch == "{":
            if depth == 0:
                out.append(default_rule("".join(lit)) if not (cell == 23 and CELL23_DEFAULT_OFF) else "".join(lit)); lit = []
                j, d = i, 0
                while True:
                    if tok[j] == "{": d += 1
                    elif tok[j] == "}":
                        d -= 1
                        if d == 0: break
                    j += 1
                expr = tok[i:j+1]
                m = re.fullmatch(r"\{(['\"])(.*?)\1(:[<>^]\d+)\}", expr)
                if m and m.group(2) in HEADERS:
                    new = HEADERS[m.group(2)]; width = int(re.search(r"\d+", m.group(3)).group(0)); assert len(new) <= width, (expr, new)
                    expr = "{" + m.group(1) + new + m.group(1) + m.group(3) + "}"
                out.append(expr); i = j + 1; continue
        lit.append(ch); i += 1
    out.append(default_rule("".join(lit)) if not (cell == 23 and CELL23_DEFAULT_OFF) else "".join(lit))
    return "".join(out)
changes = []
for ci, c in enumerate(nb.cells):
    if c.cell_type != "code": continue
    src = c.source
    for was, now in EXPLICIT.get(ci, []):
        n = src.count(was); assert n >= 1, (ci, was); src = src.replace(was, now); changes.append((ci, "explicit", was.replace("\n", "\\n"), now.replace("\n", "\\n")))
    toks = list(tokenize.generate_tokens(io.StringIO(src).readline))
    lines = src.split("\n"); edits = []
    for t in toks:
        if t.type == tokenize.COMMENT:
            new = default_rule(t.string) if not (ci == 23 and CELL23_DEFAULT_OFF) else t.string
        elif t.type == tokenize.STRING:
            new = fix_string(t.string, ci)
        else: continue
        if new != t.string: edits.append((t.start, t.end, t.string, new))
    # apply from the end so that positions stay valid
    offs = [0]
    for l in lines: offs.append(offs[-1] + len(l) + 1)
    for (sr, sc), (er, ec), old, new in sorted(edits, reverse=True):
        a, b = offs[sr - 1] + sc, offs[er - 1] + ec
        assert src[a:b] == old; src = src[:a] + new + src[b:]
        changes.append((ci, "rule", old, new))
    compile(src, f"cell{ci}", "exec")
    c.source = src
# residue: whole-word 'prior' left in comments and strings
left = []
for ci, c in enumerate(nb.cells):
    if c.cell_type != "code": continue
    for t in tokenize.generate_tokens(io.StringIO(c.source).readline):
        if t.type in (tokenize.COMMENT, tokenize.STRING) and not re.fullmatch(r"""[rbfRBF]*["']priors?["']""", t.string):
            s = t.string
            for k in KEEP: s = re.sub(k, "", s)
            for m in re.finditer(r"\b[Pp]riors?\b", s):
                left.append((ci, t.start[0], s[max(0, m.start()-45): m.end()+25].replace("\n", " ")))
if "--show" in sys.argv:
    for ci, kind, old, new in changes:
        d = [(o, n) for o, n in zip(old.split("\n"), new.split("\n")) if o != n] if kind == "rule" else [(old, new)]
        for o, n in d: print(f"[{ci}] - {o.strip()[:150]}\n[{ci}] + {n.strip()[:150]}")
print("tokens changed:", len(changes), "| uses left outside the kept categories:", len(left))
for l in left: print("  LEFT", l)
if "--write" in sys.argv:
    out = sys.argv[sys.argv.index("--write") + 1]; assert out != SRC
    nbformat.write(nb, out); print("written to", out)
