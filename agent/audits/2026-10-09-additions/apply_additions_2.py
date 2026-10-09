"""Apply the additions of revision 2, section 22.55, that waited for the notebook table.

Usage, from the repository root:
    .venv/bin/python agent/audits/2026-10-09-additions/apply_additions_2.py check
    .venv/bin/python agent/audits/2026-10-09-additions/apply_additions_2.py apply

Each edit is (identifier, mode, anchor, text). The anchor must occur exactly once.
"""
import pathlib
import re
import sys

OUTLINE = pathlib.Path("thesis_outline/integrated_outline.md")

A4 = (r"""- **The number of atoms.** The support is also conditional on the number of atoms. H1 is stated at \(n=10\), a stipulated value (§3.3). Empirically, at each setting the mode position criterion holds from a least number of atoms upward and fails below the least number of atoms. The least number of atoms depends on the lexical strength, on the base world prior and on the half-width (nb appdx. A):

  | \(\Lambda\) | \(Z\) | \(\mathcal N(0,1)\) | \(\mathrm{Beta}(1,1)\) | \(\mathrm{Beta}(1,3)\) | \(\mathrm{Beta}(3,1)\) | \(\mathrm{Beta}(64,1)\) |
  |---:|---:|---:|---:|---:|---:|---:|
  | 512 | 6 | 7 | 8 | 7 | 8 | 10 |
  | 128 | 6 | 5 | 7 | 5 | 7 | 14* |
  | 32 | 6 | 3 | 5 | 2 | 6 | 17* |
  | 8 | 6 | 2 | 2 | 2 | 4* | 19* |
  | 512 | 5 | 5 | 6 | 5 | 6 | 7 |
  | 512 | 7 | 10 | 12 | 10 | 12 | 16 |

  Each cell gives the least \(n\) at which the settled mode under *some* lies outside the cell of *all*. An asterisk marks a cell at which an entry does not hold against the base world prior; a cell with an asterisk lies outside the domain of H1. At \(\Lambda=512\) and \(Z=6\), \(n=10\) is the least number of atoms at which H1 holds under all five base world priors. Below the least number of atoms the architecture does more than withhold the implicature. From three to six atoms at \(\Lambda=512\) and \(Z=6\), under the four diffuse base world priors, the literal listener's mode lies outside the cell of *all*, and the settlement moves the mode into the cell of *all*. Under \(\mathcal N(0,1)\) at \(\Lambda=512\), the normalized mass on the cell of *all* is 1.00 at \(n\le4\), 0.98 at \(n=5\), 0.91 at \(n=6\), 0.43 at \(n=7\), 0.18 at \(n=8\) and 0.01 at \(n=10\). A smaller \(n\) and a larger \(Z\) both widen the cell of *all* in \(\zeta\); whether the dependence on \(n\) and the dependence on \(Z\) have one cause is not established. The present architecture does not implement any mechanism that represents exhaustification, so the least number of atoms is the number from which the implicature holds independent of exhaustivity (§5.2.3).
""")

EDITS = [
    ("A4 §4.1.7 bullet", "before",
     "- **Additional finding: strengthening, as a directional prediction.**", A4),
    ("A1 §0 thesis", "replace",
     "The implicature result is conditional on the stipulated grid half-width (§4.1.7).",
     "The implicature result is conditional on the number of atoms (§4.1.7), given stated boundary conditions (§4.1.2)."),
    ("A6 §3.3 pointer", "replace",
     "The value \\(n=10\\) is stipulated as well; what fixes \\(n\\) is left open (nb appdx. A).",
     "The value \\(n=10\\) is stipulated as well; what fixes \\(n\\) is left open (nb appdx. A), and how the implicature result depends on \\(n\\) is reported in §4.1.7."),
    ("A8 §6.7 second sentence", "replace",
     "At the stipulated half-width \\(Z=6\\), wherever the lexical entries hold against the base world prior, the settled belief under *some* has its mode outside the cell of *all* (§4.1.7).",
     "Given stated boundary conditions (§4.1.2) and at the stipulated number of atoms \\(n=10\\), wherever the lexical entries hold against the base world prior, the settled belief under *some* has its mode outside the cell of *all* (§4.1.7)."),
    ("A8 §6.7 fourth sentence", "replace",
     "The result is conditional on the truncation: from \\(Z=7\\) the result fails over most of the domain (§4.1.7).",
     "The result is conditional on the number of atoms: at the settings of §4.1.4 the result fails below a least number of atoms, and the least number lies between 7 and 10 according to the base world prior (§4.1.7)."),
]


def main():
    mode = sys.argv[1]
    text = OUTLINE.read_text()
    ok = True
    for ident, how, anchor, new in EDITS:
        n = text.count(anchor)
        if n != 1:
            print(f"{ident}: anchor occurs {n} times")
            ok = False
    print("check:", "passed" if ok else "FAILED", f"({len(EDITS)} anchors)")
    if mode != "apply" or not ok:
        sys.exit(0 if ok else 1)
    out = text
    for ident, how, anchor, new in EDITS:
        out = out.replace(anchor, new + anchor) if how == "before" else out.replace(anchor, new)
    OUTLINE.write_text(out)
    w = lambda s: len(re.findall(r"\S+", s))
    print(f"applied {len(EDITS)} edits; words {w(text):,} -> {w(out):,}")


if __name__ == "__main__":
    main()
