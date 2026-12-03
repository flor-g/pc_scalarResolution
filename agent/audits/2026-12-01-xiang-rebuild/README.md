# Rebuild of `data/xiang_2022/xiang_items.csv` (2026-12-01)

Findings F1 and F2 of `agent/2026-12-01-draft2-and-figures.md`. Experiment 1 of Xiang et al. (2022)
spells one image set `curved_greenline`; Experiments 2 and 3 spell it `curved-greenline`. The 2026-09-17
derivation joined on the names as spelled, so the set's Experiment 3 and Experiment 2 cells were left
empty although the authors' files hold them. `rebuild_xiang_items.py` re-derives the file from the
authors' four source files and joins with `-` read as `_`.

## Source files

From the authors' OSF node, **https://osf.io/nr6a4/** (CC-BY), downloaded 2026-12-01. Not vendored
(the user, 2026-09-22: ship the aggregate, not its sources), except `Expt2.adjTVJ.csv`, which is
`data/xiang_2022/Expt2.adjTVJ.csv`.

| file | OSF folder | download | sha256 |
|---|---|---|---|
| `expt1.priors.adjsplitted.byitem.csv` | `Expt1.priors` | https://osf.io/download/axub8/ | `18229b27316d6559cc93177826a1b596e05d14b071d521051468ea522b499d76` |
| `adj_info.csv` | `Expt1.priors` | https://osf.io/download/kufct/ | `3afc3d38de20d4d0defdbd3d94322a500eb6db2514b04652018a030f857e6cf3` |
| `adj.posterior.judgment.results.csv` | `Expt3.posterior_degrees` | https://osf.io/download/9ycbg/ | `f45c648761676b4272f74c54ba029dcf9a10e069b0e47b38565ac2b4961c852e` |
| `Expt2.adjTVJ.csv` | `Expt2.Truth_value_judgment` | https://osf.io/download/euvws/ | `0b4827f8b2ce1b37eb1a89ca2d3d3d3cc6593de9c19b159d39824c50ddc4b423` |

## Running

Download the four files into one new, empty folder outside the repository, then, from the root:

```
.venv/bin/python agent/audits/2026-12-01-xiang-rebuild/rebuild_xiang_items.py SOURCES_DIR --compare data/xiang_2022/xiang_items.csv
```

The output goes to `xiang_items.rebuilt.csv` beside the script unless `--out` names another path. The
script refuses to write `data/xiang_2022/xiang_items.csv`; that file is replaced by hand, and its
sha256 in `data/xiang_2022/README.md` and `check_data.py` updated with it.

## Result (`rebuild_output.txt`)

- **As spelled** (`--underscore-join`): byte-identical to the file shipped before 2026-12-01, sha256
  `c23d930d…`, ten absent Experiment 3 cells. The 2026-09-17 derivation is therefore reproduced exactly.
- **`-` read as `_`**: sha256 `865ee7ae…`, no absent cells. It differs from the old file in the ten
  `curved_greenline` rows only: *curved* (minimum) gains 29 Experiment 3 and 24 Experiment 2
  responses per position, *straight* (maximum) 35 and 35.

The rebuilt file replaced `data/xiang_2022/xiang_items.csv` on 2026-12-01 (item 8 of the change record).
