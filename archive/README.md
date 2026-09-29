# Archive

Files here are **not part of the paper's materials**. They are kept so that nothing is hidden.

## `appendix_E.ipynb` (retired 2026-09-29)

This notebook proposed a descending relay, \(r = B\varphi_u\), to make the update of \(\theta_u\)
local at \(m > 1\). The relay does not do that:

- The update \(\langle\varepsilon_S, r\rangle\) equals \(\sum_j \varphi_{u,j}\langle b_j, \varepsilon_S\rangle\)
  (its Eq. E4a). That is `main.ipynb`'s Eq. (B4) again, and no unit receives it.
- The relay-to-error connection runs between \(K\) different neurons on each side, so a gain shared
  across it is weight sharing.
- The forward sum the relay relocates was already local computation.

The user retired the relay on 2026-09-29. The finding, and what it changes, are recorded in
`thesis_outline/revision 3.md`.

The notebook is kept as it stood at retirement and is not maintained. Its Code Cell E3 reads
`main.ipynb` by a relative path and compares against main's stored output, so it will not run from
this folder, and it would not match main after later edits.
