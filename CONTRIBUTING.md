# Contribution statement

This repository has three contributors. The account of each contributor's work below is taken from
the git history of `main`. The contribution statement of the paper itself, which rates the student's
and the supervisor's roles, is [`thesis/contribution_statement.md`](thesis/contribution_statement.md).

| Contributor | GitHub account | Commits | Period |
|---|---|---|---|
| Sicong Flora Gu | [`flor-g`](https://github.com/flor-g) (commits as Flo G) | 611 | 13 September – 4 December 2026 |
| Stella Wang | [`hyperstella`](https://github.com/hyperstella) | 9 (7 changes, 2 merges) | 4 December 2026 |
| Claude Opus 5.5 (Anthropic), through Claude Code; Claude Opus 5 until 23 September 2026 | — | 16 as author; co-author of 603 of Flo G's commits | 13 September – 5 December 2026 |

## Sicong Flora Gu

Flora is the author of the thesis and of the research in this repository. She
posed the research question, designed the architecture and its evaluation, and directed and approved
every change recorded in the history. The 611 commits made as Flo G cover the following work:

- the architecture and its implementation in [`main.ipynb`](https://github.com/flor-g/pc_scalarResolution/blob/notebook-final/main.ipynb), including the derivations,
  the simulations, the evaluation criteria and the appendices, and the descending relay of
  Appendix E, which was later retired;
- the audits and probes that checked the notebook's numbers and claims, together with the record of
  decisions taken on their findings;
- the preparation of the published data of Xiang, Kennedy, Xu and Leffel (2022) in
  [`data/xiang_2022/`](data/xiang_2022/README.md) and the comparison of the model with those data;
- the thesis outline and its revision records, the drafts, and the short version submitted as the
  paper, [`thesis/short_version.md`](thesis/short_version.md), with its LaTeX build.

Of these 611 commits, 603 carry a `Co-Authored-By: Claude` trailer: they were made in Claude Code
sessions that Sicong Flora Gu directed (see *Claude* below).

## Stella Wang

Stella is a fourth-year undergraduate student at Columbia University. On December 4th 2026, 
she reviewed Flora's draft and tightened the results sections and fixed a missing part of 
the evaluations in [`main.ipynb`](https://github.com/flor-g/pc_scalarResolution/blob/notebook-final/main.ipynb); every change has been reviewed and approved by Flora:

- [flor-g/pc_scalarResolution#2](https://github.com/flor-g/pc_scalarResolution/pull/2), merged at
  [`c845254`](https://github.com/flor-g/pc_scalarResolution/commit/c845254):
  - revised §4.3 and §4.4 around what the results show
    ([`e5f705f`](https://github.com/flor-g/pc_scalarResolution/commit/e5f705f));
  - numbered the tables in §4.3 and §5.2
    ([`ae1a292`](https://github.com/flor-g/pc_scalarResolution/commit/ae1a292));
  - added the discussion of the mass on the cell of *all* after Table 1 in §4.3
    ([`4938a52`](https://github.com/flor-g/pc_scalarResolution/commit/4938a52));
  - revised §5.2 around what the results show
    ([`bd5c733`](https://github.com/flor-g/pc_scalarResolution/commit/bd5c733));
  - updated the word count on the title page, and then corrected it to 5,479
    ([`6a729ff`](https://github.com/flor-g/pc_scalarResolution/commit/6a729ff),
    [`5082f72`](https://github.com/flor-g/pc_scalarResolution/commit/5082f72)).
- [flor-g/pc_scalarResolution#3](https://github.com/flor-g/pc_scalarResolution/pull/3), merged at
  [`ecf0124`](https://github.com/flor-g/pc_scalarResolution/commit/ecf0124):
  - made every ladder in the grid half-width $Z$ in `main.ipynb` run each whole number from 5 to 10,
    which adds $Z = 9$, by reading one shared list, `HALF_WIDTHS`
    ([`78deae2`](https://github.com/flor-g/pc_scalarResolution/commit/78deae2)).

## Claude

Claude, Anthropic's AI model, contributed through Claude Code, under the direction of Sicong Flora
Gu. The model is Claude Opus 5.5, as the `Co-Authored-By` trailer of each commit from 23 September
2026 (21:16, [`ff79294`](https://github.com/flor-g/pc_scalarResolution/commit/ff79294)) onwards
names it. The 172 earlier commits, from 13 to 23 September 2026, name Claude Opus 5. The contribution
takes two forms in the history.

First, Claude is the co-author of 603 of the 611 commits made as Flo G, which were written in local
Claude Code sessions. These commits are listed under Sicong Flora Gu above.

Second, Claude is the author of 16 commits made from Claude Code sessions on the web between
1 and 5 December 2026. Each commit was made at the request of Sicong Flora Gu:

- the plotting code in [`figures/`](figures/README.md) and the rendered figures for Draft 2
  ([`be574d0`](https://github.com/flor-g/pc_scalarResolution/commit/be574d0));
- the first version of Draft 2 with its figures, LaTeX build and PDF, which Sicong Flora Gu then
  revised ([`6be92ed`](https://github.com/flor-g/pc_scalarResolution/commit/6be92ed));
- the derivation of the RSA kernel result in `main.ipynb`, Appendix D §6
  ([`957c4c3`](https://github.com/flor-g/pc_scalarResolution/commit/957c4c3));
- the conversion of Draft 2 for editing in Obsidian
  ([`1ab0760`](https://github.com/flor-g/pc_scalarResolution/commit/1ab0760),
  [`e77a4aa`](https://github.com/flor-g/pc_scalarResolution/commit/e77a4aa),
  [`0f661cb`](https://github.com/flor-g/pc_scalarResolution/commit/0f661cb),
  [`a13b75a`](https://github.com/flor-g/pc_scalarResolution/commit/a13b75a));
- change records and the composition guide
  ([`c6bdde4`](https://github.com/flor-g/pc_scalarResolution/commit/c6bdde4),
  [`221465a`](https://github.com/flor-g/pc_scalarResolution/commit/221465a),
  [`18d6b5a`](https://github.com/flor-g/pc_scalarResolution/commit/18d6b5a),
  [`059814c`](https://github.com/flor-g/pc_scalarResolution/commit/059814c));
- the preparation of the repository for public release: the removal of local paths, the archiving
  of the working records and backups, and the removal of references to files that are no longer
  public ([`caca943`](https://github.com/flor-g/pc_scalarResolution/commit/caca943),
  [`9e3bfa8`](https://github.com/flor-g/pc_scalarResolution/commit/9e3bfa8),
  [`3521f5d`](https://github.com/flor-g/pc_scalarResolution/commit/3521f5d),
  [`e1f42f5`](https://github.com/flor-g/pc_scalarResolution/commit/e1f42f5),
  [`40e6ee0`](https://github.com/flor-g/pc_scalarResolution/commit/40e6ee0)).

### Where the uses of Claude are recorded

All uses of Claude can be found in `agent/history.md` in the git history, at
[`6c48557`](https://github.com/flor-g/pc_scalarResolution/blob/6c48557/agent/history.md). The file is
the consolidated record of the project's working process. It is kept out of the public tree with the
other working records: it was removed from `main` at
[`3521f5d`](https://github.com/flor-g/pc_scalarResolution/commit/3521f5d), and it was committed once
more at `6c48557` and removed again by the next commit. Every commit made with Claude falls under one
of its records, and its ledger lists the records with their dates and numbers of commits. Records 1–32
were written while the work was done; each keeps the user's instruction, the decisions, the tasks,
the verification and the findings. Records 33–40 were reconstructed on 7 December 2026 from the
commit messages, for the 105 commits that no earlier record covered, and list each of those commits.
Record 41 records this statement and gives the counts by model.
