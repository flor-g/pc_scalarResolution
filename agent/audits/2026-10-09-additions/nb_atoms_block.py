"""Open task EP-T2 (revision 2, section 22.54): the block `atoms_threshold_report` of Code Cell A
and the paragraph of Appendix A that states what the block prints.

Usage, from the repository root:
    .venv/bin/python agent/audits/2026-10-09-additions/nb_atoms_block.py test
        runs the block against Code Cell 1 of main.ipynb without executing the notebook
    .venv/bin/python agent/audits/2026-10-09-additions/nb_atoms_block.py apply NOTEBOOK
        inserts the block and the paragraph into NOTEBOOK (anchors validated once, one write)

The block's source and the paragraph are the two strings below; `apply` inserts them verbatim.
"""
import contextlib
import io
import json
import sys

BLOCK = r'''

# `granularity_report` runs a ladder in n, and a ladder brackets a change of status. The block
# below runs every n on a range and reports where the mode position criterion is first met
# under "some". It reads delta_like_row from Code Cell 2b, as `peak_locality_report` does.
ATOM_SETTINGS = ((512.0, 6.0), (128.0, 6.0), (32.0, 6.0), (8.0, 6.0),
                 (512.0, 5.0), (512.0, 7.0), (512.0, 8.0))      # (Lambda, Z)


def atoms_threshold_report(net, settings=ATOM_SETTINGS, top=40, detail_top=12,
                           spacing=NODE_SPACING):
    """The least n at which the mode position criterion of Text cell 4 is met under "some".

    Every n from 2 to `top` that the grid admits (theta_L < Z) is run, at each setting
    (Lambda, Z) and under Part D's four base world priors and Text cell 4b's delta-like one. A
    setting's entry is the least n at which the mode of phi_S* lies outside the cell of "all",
    zeta < theta_L. The half-width is varied at the default grid's node spacing, as in
    `half_width_report`, so that truncation moves and resolution does not.

    An entry of the lexicon holds where its leak is below 1/2 (Eq. 40). '*' marks a least n at
    which the largest leak over the three utterances is not below 1/2.

    n is STIPULATED at 10 in every other cell (O1), and n is resolved here only as finely as
    the grid resolves theta_L (see `granularity_report`).

    This cell reports statuses and takes no position on what any of them means
    (Text cell 4, B10).
    """
    priors = {**BASE_WORLD_PRIORS,
              **{name: prior for name, (prior, _) in delta_like_row().items()}}
    met = lambda flag: "met" if flag else "no"
    to_s = lambda value: 1.0 / (1.0 + math.exp(-value))

    def probe_at(atoms, strength, Z, prior):
        return net.respawn(num_atoms=atoms, lexical_strength=strength, base_prior=prior,
                           grid_half_width=Z, num_nodes=int(round(2 * Z / spacing)) + 1)

    def outside(p, field):
        return float(p.zeta[int(torch.argmax(field))]) < p.theta_L

    def holds(p):
        leaks = []
        for y in UTTERANCES:
            belief = p.read_out(p.closed_form_fixed_point(y)[0])
            excluded = exclusion_indicator(y, p.zeta, p.theta_L)
            leaks.append(float((p.weights * belief * excluded).sum()))
        return max(leaks) < 0.5

    def least(strength, Z, prior):
        admitted = [a for a in range(2, top + 1) if math.log(2 * a - 1) < Z]
        status = []
        for atoms in admitted:
            p = probe_at(atoms, strength, Z, prior)
            status.append(outside(p, p.closed_form_fixed_point("some")[0]))
        if not any(status):
            return None, True, False
        first = status.index(True)
        return (admitted[first], holds(probe_at(admitted[first], strength, Z, prior)),
                not all(status[first:]))

    print("APPENDIX A: THE LEAST n AT WHICH THE MODE POSITION CRITERION IS MET UNDER \"some\" (Eq. A5)")
    print(f"  n is STIPULATED at 10 in every other cell (O1). Every n from 2 to {top} that the grid admits")
    print("  (theta_L < Z) is run. An entry is the least n at which the mode of phi_S* lies outside the")
    print("  cell of \"all\", zeta < theta_L. '*' marks a least n at which an entry of the lexicon does")
    print("  not hold (largest leak over the three utterances not below 1/2, Eq. 40). K keeps the")
    print("  default grid's node spacing.")
    print(f"    {'Lambda':>6}{'Z':>6}{'K':>5}" + "".join(f"{name:>13}" for name in priors))
    unmet_again = 0
    for strength, Z in settings:
        cells = []
        for prior in priors.values():
            atoms, held, again = least(strength, Z, prior)
            unmet_again += again
            cells.append(f"{'none' if atoms is None else atoms}{'' if held else '*'}")
        print(f"    {strength:>6g}{Z:>6.1f}{int(round(2 * Z / spacing)) + 1:>5}"
              + "".join(f"{cell:>13}" for cell in cells))
    print(f"  entries at which the criterion, once met, is unmet at a larger n up to {top}: "
          f"{unmet_again} of {len(settings) * len(priors)}")
    print()

    strength, Z = settings[0]
    print(f"  AROUND THE LEAST n, at Lambda = {strength:g}, Z = {Z:g}: the mode position criterion for the")
    print("  mode of phi_S* under \"some\", and in brackets the same for the literal listener's mode.")
    print(f"    {'n':>4}{'theta_L':>9}" + "".join(f"{name:>13}" for name in priors))
    for atoms in range(2, detail_top + 1):
        cells = []
        for prior in priors.values():
            p = probe_at(atoms, strength, Z, prior)
            settled = outside(p, p.closed_form_fixed_point("some")[0])
            literal = outside(p, p.literal_fixed_point("some"))
            cells.append(f"{met(settled)} [{met(literal)}]")
        print(f"    {atoms:>4}{p.theta_L:>9.4f}" + "".join(f"{cell:>13}" for cell in cells))
    print()

    print(f"  THE DEFAULT BASE WORLD PRIOR at Lambda = {strength:g}, Z = {Z:g}: the mode of phi_S* and the")
    print("  lower end of the cell of \"all\", both in s, and the q-mass on the cell.")
    print(f"    {'n':>4}{'theta_L':>9}{'mode (s)':>10}{'cell from (s)':>15}{'P(all | some)':>15}{'theta_u*':>11}")
    for atoms in range(2, detail_top + 1):
        p = probe_at(atoms, strength, Z, priors["gaussian"])
        settled = p.closed_form_fixed_point("some")[0]
        upper = (p.zeta > p.theta_L).to(p.dtype)
        mass = float((p.weights * p.read_out(settled) * upper).sum())
        print(f"    {atoms:>4}{p.theta_L:>9.4f}{to_s(float(p.zeta[int(torch.argmax(settled))])):>10.4f}"
              f"{to_s(p.theta_L):>15.4f}{mass:>15.4f}{float(p.theta_u):>11.1f}")
    print()
'''

CALL = "atoms_threshold_report(evaluation_network)\n"

PARAGRAPH = r'''**The least $n$ at which the mode position criterion is met.** A ladder brackets a change of status, and the cell's last block locates one: the least $n$ at which, under *some*, the mode of $\varphi_S^\ast$ lies outside the cell of *all*. The block runs every $n$ from $2$ to $40$, at four lexical strengths with $Z=6$ and at three further half-widths with $\Lambda=512$, under Part D's four base world priors and Text cell 4b's delta-like base world prior, and it marks a least $n$ at which an entry of the lexicon does not hold. At $\Lambda=512$ and $Z=6$ the least $n$ reads $7$, $8$, $7$, $8$ and $10$, and every entry holds at each of them. Under Part D's four base world priors the least $n$ is no larger at a smaller $\Lambda$ ($5$, $7$, $5$, $7$ at $\Lambda=128$) and is larger at a larger $Z$ ($10$, $12$, $10$, $12$ at $Z=7$); under the delta-like base world prior the least $n$ at a smaller $\Lambda$ is larger, and an entry does not hold there. In no setting is the criterion, once met, unmet at a larger $n$ that was run. Below the least $n$ at $\Lambda=512$ and $Z=6$, from $n=3$ to $n=6$, the literal listener's mode meets the criterion under each of Part D's four base world priors and the mode of $\varphi_S^\ast$ does not; under the default base world prior $P(\text{all}\mid\textit{some})$ reads $0.9999$ at $n=4$, $0.4259$ at $n=7$ and $0.0088$ at $n=10$. The cell prints it, and this appendix draws nothing from it.

'''

CODE_ANCHOR = "\n\nutterance_level_report(evaluation_network)\n"
CALL_ANCHOR = "h1_domain_report(evaluation_network)"
TEXT_ANCHOR = "**Finding the mode by comparing neighbours.**"


def source(cell):
    return "".join(cell["source"])


def test():
    nb = json.load(open("main.ipynb"))
    g = {}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(source(nb["cells"][5]), "code cell 1", "exec"), g)
    # the names the block reads from Code Cells 2, 2b and A, with the values those cells give
    g["NODE_SPACING"] = 0.12
    g["delta_like_row"] = lambda: {"delta (all)": (g["beta_world_prior"](64.0, 1.0),
                                                   {"lexical_strength": 512.0})}
    import math
    g["math"] = math
    exec(compile(BLOCK, "block", "exec"), g)
    g["atoms_threshold_report"](g["LexicalPredictiveCodingNetwork"]())


def apply(path):
    import nbformat
    nb = nbformat.read(path, as_version=4)
    code, text = nb.cells[15], nb.cells[14]
    assert code.source.startswith("# === Code Cell A:"), code.source[:40]
    assert text.source.startswith('## <a id="appa"'), text.source[:40]
    for anchor, body in ((CODE_ANCHOR, code.source), (TEXT_ANCHOR, text.source)):
        assert body.count(anchor) == 1, (anchor, body.count(anchor))
    assert code.source.rstrip("\n").endswith(CALL_ANCHOR), code.source[-80:]
    assert "atoms_threshold_report" not in code.source
    new_code = code.source.replace(CODE_ANCHOR, BLOCK.rstrip("\n") + "\n" + CODE_ANCHOR)
    new_code = new_code.rstrip("\n") + "\n" + CALL.rstrip("\n")
    new_text = text.source.replace(TEXT_ANCHOR, PARAGRAPH + TEXT_ANCHOR)
    code.source, text.source = new_code, new_text
    nbformat.write(nb, path)
    back = nbformat.read(path, as_version=4)
    assert "def atoms_threshold_report" in back.cells[15].source
    assert back.cells[15].source.rstrip("\n").endswith(CALL.rstrip("\n"))
    assert "**The least $n$ at which the mode position criterion is met.**" in back.cells[14].source
    print(f"applied to {path}: Code Cell A {len(back.cells[15].source.splitlines())} lines; "
          f"nbformat {back.nbformat}.{back.nbformat_minor}")


if __name__ == "__main__":
    if sys.argv[1] == "test":
        test()
    else:
        apply(sys.argv[2])
