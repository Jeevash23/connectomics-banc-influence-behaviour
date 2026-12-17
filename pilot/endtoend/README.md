# End-to-end code check (synthetic; not a result)

Output of `run/run_all.sh --test` on 18 October 2026, run on a cloud machine (c7a.8xlarge spot, $0.103). The "units" here are pseudo-types made from random **non-descending** neurons, and their labels are random (`run/synthetic_outcomes.py`). Null draws are numbered 9100–9101. Nothing in this folder says anything about descending neurons or behaviour; it only shows that the code runs from data download to `analysis.json`.

`results/rerun/` is the analysis re-run with the final code (after three small fixes: NaN-safe AUROC, a halt if any draw 0 fails its invariants, and the seal-check path). It gave a byte-identical `analysis.json`.
