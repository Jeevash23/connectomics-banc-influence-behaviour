# Third-party inputs

The study read four BANC files and one software package. None of them is redistributed in this repository. `MANIFEST.json` lists each with its size, its SHA-256 digest as pinned in `run/fetch.sh` and `run/setup.sh`, where it is published, its licence and what it is needed for.

```bash
python3 tools/fetch_inputs.py data/raw            # every input except the 17 GB synapse table
python3 tools/fetch_inputs.py data/raw --all      # every input
python3 tools/verify_release.py --data data/raw
```

Nothing here is needed to check the files, the report, the follow-ups, the post hoc counts or the analysis. They read only the saved outputs in this repository. The inputs are needed to recompute influence and the null draws (`run/run_all.sh`).

**One input is no longer published as the study used it.** `banc_888_meta.feather` was replaced at its public address on 11 November 2026, and no version of the BANC Dataverse deposit holds the copy of 21 August 2026 that the study read. The fetch script therefore stops at its digest check for that file. The other inputs were still published with the same size on 16 December 2026, and the published influence table and the calculator were downloaded again then and matched their digests.

**Licences.** BANC data are under CC BY 4.0. Cite Bates et al. 2026 (Nature, doi:10.1038/s41586-026-10735-w) and the BANC v888 deposit (doi:10.7910/DVN/7WTH1N). The influence calculator (Ajabi, Bates and Drugowitsch, doi:10.5281/zenodo.17693838) is under the BSD-3-Clause licence.
