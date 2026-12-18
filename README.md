# Connectome influence and the behaviour evoked by descending neurons in the fly

A checked study with code, frozen records and results, by Richard Jeevash (independent researcher, jeevash@richardjeevash.com).

This repository is Study 2 of the paper "Fly connectome predictions against graded null wirings: a whole-brain spiking model and connectome influence on evoked behaviour". The paper is at https://richardjeevash.com/research-fly-whole-brain-nulls.html. Study 1 of that paper is in the repository `connectomics-fly-whole-brain-nulls`. Release v1.0 of this repository, with its attachments, is archived at Zenodo as doi:10.5281/zenodo.25366081. The study's working name was P5, and its protocol, report and code use that name. P1 in those files is Study 1. The full report is `REPORT.md`.

## The question

BANC (Bates et al., Nature 2026) is the connectome of the brain and nerve cord of one female fruit fly. Its authors give every neuron an "adjusted influence" onto each class of effector neuron, from a linear model of signal spread through the measured wiring. They checked the score only against other wiring measures.

The study asks two things. Does a descending neuron's influence profile predict which behaviour activating that neuron evokes? Does the measured wiring predict it better than null wirings that keep only some of its statistics, and better than simple wiring baselines?

**The design in brief.** The outcomes are the behaviours evoked by activating descending-neuron types, read blind from 35 published studies into a sealed table of 73 units, 55 of them measurable. Effector sub-classes are pooled into six body-part groups, and each behaviour class has signature groups fixed in advance. The endpoint is the macro-averaged one-vs-rest AUROC of the class scores, where chance is 0.5. Four null families of 100 draws each rewire the 1,679,101 connections that enter the influence computation. N1 shuffles synapse counts over the connected pairs, N2 keeps degrees, N3 keeps the connection counts between cell-type blocks, and N4 keeps every connection at the sensory and effector boundary. Three baselines are hop distance, output neuropil and the strongest single path. The protocol fixed a practical margin of 0.05.

## What it found

All results below come from one run of the frozen analysis on 18 October 2026. Gate G4 was met, so they are confirmatory as the protocol defines them.

1. **Influence predicts the evoked body part above chance.** Macro-AUROC 0.711 (95% interval 0.614 to 0.801), permutation p = 0.0002, over 55 units in four eligible classes. Per class, all legs 0.550, front legs 0.698, wings 0.723 and abdomen 0.874.
2. **Rewiring that scrambles partners removes most of it.** Degree-preserving rewiring (N2) falls to a mean of 0.501 and boundary-preserving rewiring (N4) to 0.630. The measured wiring is clearly above both, by +0.210 [+0.113, +0.300] and +0.081 [+0.011, +0.156], and no draw of either reaches it.
3. **Rewiring that keeps the connected pairs or the counts between cell types does not.** Cell-type block rewiring (N3) averages 0.695, and the measured wiring exceeds it by +0.017 [+0.002, +0.035], within the margin, although every N3 draw scores below it. The weight shuffle (N1) averages 0.722, and the difference is −0.011 [−0.034, +0.008], within the margin. 97 of the 100 weight-shuffled draws score at or above the measured wiring.
4. **Simple baselines do about as well.** The strongest single path scores 0.717, within the margin of full influence. Hop distance (0.694) and output neuropil (0.677) are not clearly worse, and both comparisons are inconclusive.

Of the five predictions written before the run, H1 (above chance), H2 (clearly above N2 and N4) and H4 (within the margin of N3) were met. H5 (clearly above hop distance and output neuropil) was not met. H3, left open, came out within the margin of N1.

## Limits

These matter as much as the findings.

- **The score above chance is carried by the best-studied types.** BANC's authors used a list of descending types with known functions to choose their influence cut-off. Leaving out the 35 units built from those types (secondary analysis S3) leaves 20 units, scored on two classes only. They give 0.475 (95% interval 0.353 to 0.621), not distinguishable from chance. S3 had no pre-set test against chance, and its interval does not rule out a moderate effect. The 35 removed units include all 6 abdomen units and 16 of the 18 high-confidence units. Whether influence fails for the remaining types or their labels are too noisy to score cannot be told apart here.
- **Within the margin of N3 does not mean that type-level statistics explain the score.** N3 keeps about half of the measured connected pairs (53.4 to 53.5%), and a quarter of neurons have no cell type and fall back to coarser labels.
- **A coarse score and a simple model.** Six effector groups and seven behaviour classes, with signatures fixed in advance as assumptions. Influence is linear, unsigned and steady-state, so an inhibitory descending neuron receives positive influence. The published table has no abdominal motor neurons, so the abdomen group rests on neurosecretory and related neurons. Grouping B, with all efferent neurons by body part, gives the same pattern (S7).
- **Heterogeneous outcomes.** Sources differ in lab, preparation, opsin, light level and sex. 24 of the 55 units carry a conflict flag, most because one source reported no effect. Many units take their primary class from one screen alone (Cande et al. 2018, 23 of the 55, a post hoc count), which used no-retinal controls only. BANC is one female fly, and many outcomes come from males.
- **Small, non-independent units.** The bootstrap treats units as independent within classes and holds null draws fixed. The comparisons are not corrected for multiplicity.
- **Degree-preserving draws are not rescaled.** Their largest eigenvalues are 0.56 to 0.70, against 1.00 for the measured wiring. Whether this contributes to N2's low score was not tested.
- **Partial blinding and the order of work.** The outcome extraction saw no wiring and no influence. The protocol's author saw a survey of outcome sources, including an earlier transcription of two screens, while writing the class scheme. The freeze is a dated local record with file digests, not an external preregistration. The protocol was written after the results of Study 1 were known and was modelled on it, and two of its predictions (H3 and H4) cite Study 1.
- **One matching question in the sealed table.** pIP10 and vpoDN were both matched to the BANC type DNp37. pIP10 was excluded as uncertain, and vpoDN was kept as a published synonym with the abdomen class. S3 removes vpoDN either way.

Section 8 of `REPORT.md` and the paper's limitations give the full list.

## How the study was run

- **The protocol.** A language-model assistant drafted the design under the author's direction. The author approved it as drafted, and it was frozen on 18 October 2026 with the SHA-256 digests of 17 files (`freeze.json`). That was before any outcome was extracted and before any influence of a descending neuron was computed. A pilot before the freeze reproduced BANC's published influence and timed every step on non-descending neurons only (`pilot/PILOT.md`).
- **The blind outcome extraction.** A separate assistant session, which saw no wiring and no influence value, read the published activation studies by fixed rules. Two further assistant sessions read some of the single-type studies under the same rules, and the extracting session checked every record they returned. The table was built by a script and sealed with file digests the same day (`outcomes/`).
- **The primary run.** One cloud machine (a c7a.16xlarge spot instance) checked the seal and the frozen files, recomputed influence on the measured wiring and on all 400 null draws, and ran the analysis. All four gates passed.
- **After the run.** The S3 list was compiled from the legend of BANC's Extended Data Fig. 5e by a reader who saw names only, and its mapping to BANC types was logged before the S3 run (`results/s3_calibration/SOURCE.md`). The agreement check, the headless comparison and later descriptive counts are labelled as follow-ups or post hoc.

## What is frozen and sealed

- **Frozen.** `freeze.json` gives the SHA-256 digests of the protocol, the extraction rules, the novelty check, the list of BANC descending types, the code and the run scripts, frozen before the run.
- **Sealed.** `outcomes/SEALED.sha256` seals the outcome table (`lines.csv`, `dn_outcomes.csv`) and its extraction log. `outcomes/SEALED.json` records the counts and the digests of the records and scripts in `outcomes/build/` that built the table.
- **Uploaded for the run.** `results/pushed-sha256.txt` lists the digest of every file uploaded to the cloud machine, and the run checked them there.
- **Per-draw profiles.** `results/predictors/nulls_parquet_sha256.txt` gives the digests of all 400 per-draw profile files the run wrote.
- `python3 tools/verify_release.py` checks every one of these, and `REDACTIONS.md` lists every file that differs from the study's own copy.

## Layout

| Path | Contents |
| --- | --- |
| `PROTOCOL.md`, `NOVELTY.md`, `freeze.json` | The frozen protocol, the novelty check made before it, and the freeze record |
| `REPORT.md` | The report of the run, with every number traced by `scripts/check_report.py` |
| `HISTORY.md` | A short dated sequence of the study |
| `outcomes/` | The rules of the blind extraction, the sealed outcome table, its extraction log, the seal, the BANC descending types the extraction could look up, and `SOURCES.md`, the 35 sources with their citations |
| `outcomes/build/` | The extraction records and the scripts that built and sealed the table |
| `code/` | Wiring loader, influence, null wirings, baselines, class scores, metrics, the predictor run and the analysis |
| `run/` | The scripts that ran on the cloud machine |
| `results/` | The analysis (`analysis.json`, `unit_scores.csv`), the S3 run, the follow-ups, the predictors and gate records, run outputs and costs |
| `results/predictors/` | Profiles of the measured wiring, the published table's rows for the descending neurons, the baselines, the run record and one JSON record per null draw (400) |
| `scripts/` | The follow-ups (`followups.py`) and the report's number check (`check_report.py`) |
| `posthoc/` | The paper's post hoc counts for Study 2 and its Study 2 figures, with the scripts that make them |
| `pilot/` | The pilot and the end-to-end check with random labels, both before the freeze |
| `notes/outcome-sources-survey-2026-10-18.md` | The survey of outcome sources made while the protocol was written, with the earlier transcription that the agreement check compares |
| `data/` | The list of third-party inputs with their digests and where they are published |
| `tools/` | Written for this release. `verify_release.py`, `fetch_inputs.py` and `compare_analysis.py` |
| `REDACTIONS.md`, `SHA256SUMS` | Every file that differs from the study's own copy, and the digest of every file |

**Results by label.** `results/analysis.json` and `results/s3_calibration/analysis.json` hold the pre-set primary and secondary analyses. `results/followups.json` holds the agreement check and the headless comparison that the protocol set out, and the descriptive S3 composition. `posthoc/posthoc_study2.json` holds descriptive counts made after the analysis, labelled post hoc in the paper.

## Reproducing

The commands below use Python 3.12. The analysis needs NumPy, pandas and pyarrow, and the figures need matplotlib (`requirements-analysis.txt`). Everything else needs only the standard library. Work in a copy of the repository, because some scripts write into `results/`.

**Check every file against the study's records.**

```bash
python3 tools/verify_release.py
```

**Rebuild the sealed outcome table from the extraction records** (needs `outcomes/build/records_agents.py`). The script writes `votes_debug.tsv` into the folder it reads, so give it a copy.

```bash
cp -r outcomes/build ../c2-build && mkdir -p ../c2-tables
python3 -I -B ../c2-build/build.py ../c2-build ../c2-tables
cmp ../c2-tables/lines.csv outcomes/lines.csv && cmp ../c2-tables/dn_outcomes.csv outcomes/dn_outcomes.csv && cmp ../c2-build/votes_debug.tsv outcomes/build/votes_debug.tsv && echo identical
```

**Check the report's numbers** (needs `outcomes/SEALED.json`). It exits with 1 and lists any number in `REPORT.md` that it cannot trace to a saved output.

```bash
python3 -I -B scripts/check_report.py
```

**Regenerate the follow-ups, the post hoc counts and the figures** (the counts need `outcomes/SEALED.json`). Each output should be byte-identical to the released one. `followups.py` writes into `results/` and the other two into `posthoc/`.

```bash
python3 -I -B scripts/followups.py
python3 -I -B posthoc/posthoc_study2.py
python3 posthoc/make_figures_study2.py
```

**Run the frozen analysis again** (needs `code/analyse.py` and the release attachment `per-draw-profiles.tar.gz`). Unpack the attachment at the top of the repository. It puts 208 profile files into `results/predictors/nulls/`. The analysis reads every profile file it finds, so its contrasts against N3 and N4 cannot be reproduced (see the next section). Everything else should come out identical.

```bash
tar -xzf per-draw-profiles.tar.gz
python3 tools/verify_release.py --profiles
mkdir -p rerun
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 code/analyse.py --outcomes outcomes/dn_outcomes.csv --pred results/predictors --out rerun
python3 tools/compare_analysis.py rerun/analysis.json
cmp rerun/unit_scores.csv results/unit_scores.csv && echo unit scores identical
```

The analysis took about 21 minutes on one core of the cloud machine with all 400 profile files.

**Recompute influence and the null draws.** This is what `run/run_all.sh` did on the cloud machine. It needs the third-party inputs listed in `data/MANIFEST.json`, about 18 GB, and a machine with many cores and enough memory for one worker per core (one recomputation took 3.1 GB in the pilot). `python3 tools/fetch_inputs.py DIR` downloads them and checks each digest. One of them can no longer be fetched (see below).

## What cannot be reproduced from this release

The run wrote one profile file per null draw, 400 in all, and the analysis used all 400 on the cloud machine. To keep the download to the laptop small, 192 of them were not brought back (draws 8 to 99 of N3 and all 100 draws of N4), and they were deleted with the machine. Their SHA-256 digests are saved in `results/predictors/nulls_parquet_sha256.txt`, and the JSON record of every draw, with its invariant checks and largest eigenvalue, is in `results/predictors/nulls/`. The 208 that were kept (all of N1 and N2, and draws 0 to 7 of N3) are in the release attachment.

- **What can be checked.** The measured scores, the test against chance, the per-class AUROCs and balanced accuracy, the contrasts with N1 and N2 and with the three baselines, S2, and the measured scores and N1 and N2 contrasts of S3 to S7. `unit_scores.csv`, the follow-ups and the post hoc counts depend on no null draw.
- **What cannot.** The contrasts against N3 and N4, with their draw counts, means and ranges, in the primary analysis and in S3 to S7. The gate G3 records of all 400 draws are released, but the profiles behind 192 of them are not.
- **What regenerating them would take.** A rerun of `code/run_primary.py` on the frozen inputs. On the study's c7a.16xlarge spot machine the predictor stage took about 18 minutes after setup and the downloads, and the whole primary run, analysis included, took 1.04 hours and cost $0.983. But the BANC metadata file that the run used, `banc_888_meta.feather` of 21 August 2026, was replaced at its public address on 11 November 2026, and no version of the BANC Dataverse deposit holds that copy. A rerun with the current file would not match the frozen digest. Whether a rerun on the frozen inputs gives byte-identical profile files has also not been tested, since the solver is iterative and the files record the library version.

## Third-party data and licences

- **Code.** MIT licence (`LICENSE`).
- **The study's own documents and outputs** (protocol, extraction rules, report, sealed table, results). CC BY 4.0.
- **BANC data** (Bates et al. 2026, doi:10.1038/s41586-026-10735-w, and the BANC v888 deposit, doi:10.7910/DVN/7WTH1N) are under CC BY 4.0. The BANC files themselves are not redistributed here, because of their size. `data/MANIFEST.json` lists them with their digests. Several released files are derived from them under that licence, among them `results/predictors/published.parquet` (the rows of BANC's published influence table for the 1,318 descending neurons in the wiring), `results/predictors/neurons.csv` and `outcomes/banc_dn_types.csv` (from BANC's metadata), and every profile computed on the BANC wiring. Please cite BANC when you use them.
- **The influence calculator** (Ajabi, Bates and Drugowitsch, Zenodo, doi:10.5281/zenodo.17693838) is under the BSD-3-Clause licence. It is not redistributed. `run/setup.sh` downloads it and checks its digest.
- **The outcome sources.** The sealed table is this study's own reading of the activation experiments in 35 published sources. It holds which line was activated, how, the behaviour class and a short pointer to the figure, not text or figures from the papers. `outcomes/SOURCES.md` lists every source with its citation and the number of records taken from it. Please cite them when you use the table.

## Use of language-model assistants

Language-model assistants helped with the code and the writing of this work, under the author's direction. Every reported result comes from the saved study outputs. The author takes full responsibility for the work.

How they were used in this study is set out above under "How the study was run".

## Citation

Please cite this repository or its Zenodo archive (doi:10.5281/zenodo.25366081) and the paper (https://richardjeevash.com/research-fly-whole-brain-nulls.html). `CITATION.cff` has the details.
