# galaxy-nuclei-changing-hendrik

- `catalog.csv`: the 23 nuclei, lead first. `change` gives the factor or the first and last line flux, `dL_W2_erg_s` the increase of nu*L_nu at 4.6 micron.
- `photometry.csv`: NEOWISE visit fluxes (quiet level = 1) and broad Halpha fluxes.
- `analyze.py`: range per object and band (standard library only).
- `pipeline/fetch_neowise.py` with `pipeline/targets.csv` (K2.x, K3.x are internal numbers): rebuilds the NEOWISE light curves.
- `pipeline/broad_line_fit.py`: the broad-line fit as used (provenance; comments partly in German, local paths replaced by placeholders).
