# P5 protocol

**Frozen 18 October 2026 at 17:58 (+0530), after the author approved it and before any outcome was extracted or any influence of a descending neuron was computed.** The SHA-256 digests of this file, the extraction instructions, the code and the run scripts are in `freeze.json`. Later changes go in dated amendments at the end, and earlier text is not edited.

## 1. Question and predictions

BANC (Bates et al., Nature 2026) gives every neuron an "adjusted influence" onto each class of effector neuron. The score comes from a linear model of signal spread through the measured brain-and-nerve-cord wiring. Its authors checked it only against other wiring measures. P5 asks two questions:
1. Does a descending neuron's influence profile predict which behaviour activating that neuron evokes?
2. Does BANC's measured wiring predict it better than the same computation on null wirings that keep only some of its statistics, and better than simple wiring baselines?

This is P1's question (`../P1-null-wiring-benchmark/`) asked of a second fly (female, brain plus nerve cord), with a different model (linear influence instead of a spiking simulation) and different outcomes (behaviour instead of neural activity).

Predictions written before any result exists. Each can fail.
- **P5-H1.** The measured influence scores discriminate the evoked behaviour class clearly above chance (section 6).
- **P5-H2.** They are clearly above degree-preserving rewiring (N2) and boundary-preserving rewiring (N4), because both scramble which interior neurons a descending neuron reaches.
- **P5-H3.** Their advantage over the weight shuffle (N1) is uncertain. In P1, measured wiring beat the weight shuffle by a wide margin, but influence here uses input fractions, which partly survive a shuffle of synapse counts.
- **P5-H4.** They fall within the margin of cell-type-block rewiring (N3), as P1 found for type-level wiring.
- **P5-H5.** They are clearly above the hop-distance and output-neuropil baselines. Whether they beat the strongest single path is uncertain.

## 2. Data and software

| Item | Version | SHA-256 | Licence |
| --- | --- | --- | --- |
| `banc_888_proofread_influence.sqlite` (wiring BANC used for influence: v2 edgelist restricted to proofread neurons) | bucket copy of 15 May 2026 | `9fd03b11…f062ba0` | CC BY 4.0 |
| `banc_888_meta.feather` | bucket copy of 21 August 2026 | `86ccf5df…f3780098` | CC BY 4.0 |
| `influence_all_to_effector_subclass.parquet` (published scores) | 17 May 2026 | `db8ead02…649eac2f` | CC BY 4.0 |
| `banc_888_synapses_v2_enriched.parquet` (output-neuropil baseline only) | bucket copy | `e75d1430…d832092` | CC BY 4.0 |
| ConnectomeInfluenceCalculator | v0.4, Zenodo 17693838 | zip `0c41b817…bbcbc` | BSD-3-Clause |

Full digests are in `run/fetch.sh` and `run/setup.sh`. The data come from the public SJCABS bucket (`lee-lab_brain-and-nerve-cord-fly-connectome/compiled_data/banc_888/`) and are downloaded only on AWS machines. Software versions are pinned in `run/setup.sh`: Python 3.12.15, PETSc and SLEPc 3.26.0 with their Python wrappers, NumPy 2.5.4, SciPy 1.18.1, pandas 3.0.6 and pyarrow 25.0.0, all from conda-forge.

## 3. Outcomes

**The unit** is a descending-neuron type as the literature names it, mapped to one or more BANC cell types. Each unit gets one primary behaviour class, plus every class reported for it.

**Sources.** Braun et al. 2024 (12 lines, intact and headless, no-GAL4 controls); Cande et al. 2018 (Figure 6B: per-type phenotypes from 130 split lines, freely moving males, no-retinal controls); Namiki et al. 2022 (tethered-flight wing screen); and about 25 studies of single descending-neuron types, all listed in `outcomes/EXTRACTION.md`, section 2. A capped further search adds anything published since.

**Behaviour classes and the effector groups each mainly uses:**

| Class | Behaviours | Signature groups |
| --- | --- | --- |
| `all_legs` | Walking forward or backward, turning, running, speed and stride changes, landing-like leg extension, leaning | front leg, middle leg, hind leg |
| `front_legs` | Anterior grooming by the front legs, front-leg rubbing, anterior reaching | front leg |
| `hind_legs` | Posterior grooming by the hind legs, hind-leg rubbing | hind leg |
| `wings` | Wing extension or vibration, wingbeat changes, flight saccades | wing |
| `takeoff` | Escape take-off, jumping | middle leg, wing |
| `abdomen` | Abdomen bending or curling, ovipositor extension, egg deposition | abdomen |
| `neck` | Head movements | neck |

Freezing or stopping, proboscis extension and "no phenotype" are recorded but excluded. BANC's effector table has no proboscis effectors, and stopping uses no particular body part. Cande et al.'s "wing and abdomen movements" is ambiguous unless the source names the specific behaviour.

**Extraction rules** are in `outcomes/EXTRACTION.md`, which is part of this protocol. In short:
- one vote per source;
- freely moving preparations decide before tethered or headless ones;
- a study of the single type outranks a screen;
- remaining ties are excluded as conflicts;
- lines labelling more than one type are left out;
- units are matched to BANC by exact name, then by cross-dataset name, then by published synonym, and uncertain matches are left out.

**Blind extraction.** A separate assistant session extracts the outcomes and seals them (`outcomes/SEALED.sha256`) before any influence of a descending neuron is computed. Neither that session nor the protocol's author has seen such a value. The protocol's author saw only BANC's descending-neuron names and neuron counts (`outcomes/banc_dn_types.csv`).

**Leaky Chrimson (Tadres et al. 2025).** GAL4-independent Chrimson expression gives false functional connections in imaging. Withholding retinal does not control for it, and a no-GAL4 or empty-split control does. Braun et al. used no-GAL4 controls. Cande et al. used only no-retinal controls of the same genotype, so a light response shared across lines could in principle show up as a phenotype. Each unit records whether its primary class rests on a no-GAL4-controlled source, and secondary analysis S5 keeps only those units. Tadres et al. tested imaging, not behaviour, so the size of the problem for behaviour is unknown.

## 4. Predictors

**Measured influence (M).** BANC's published effector table: for each neuron, raw influence summed over each effector sub-class. The pilot recomputed it from the SQLite wiring with the calculator v0.4 and matched it to within 1.4×10⁻¹² in adjusted influence. The recipe: edges with at least 5 synapses; weight = fraction of the target's input synapses; unsigned; matrix rescaled so its largest real eigenvalue is at most 0.99; steady state r = −(W̃ − I)⁻¹ s.

**Effector groups (grouping A, primary).** Groups are built from BANC's published sub-classes:
- front leg, middle leg, hind leg: the respective motor neurons;
- wing: wing power, steering and tension motor neurons, plus haltere power and steering neurons;
- neck: neck pitch, roll, roll-pitch and yaw motor neurons;
- abdomen: abdominal neurosecretory cells, abd_Dsx_OA, ab-PDF and abdominal strand neurons.

Neurosecretory cells of other body parts, digestive, neurohaemal, retrocerebral and corpus allatum cells, and wing peripheral intrinsic neurons belong to no group.

**Grouping B (secondary analysis S7).** All efferent neurons (1,014 in the wiring), grouped by `body_part_effector` with the same six groups. This includes the 298 efferent neurons that lack a sub-class and are therefore missing from the published table. The table's abdominal sub-classes hold 119 neurons, none of them motor neurons, while 260 efferent neurons are annotated as abdominal.

**Null families** (`code/nulls.py`). Each family rewires only the 1,679,101 edges that enter the influence computation, and keeps the neuron set and the edge count. Weights are then recomputed by BANC's rule: count divided by the receiving neuron's total input. Each neuron keeps its sub-threshold and non-proofread input, and weights are rounded to 6 decimals as in the source file. The calculator then runs on each null wiring exactly as on the measured one, including the eigenvalue rule.

| Family | Keeps | Removes |
| --- | --- | --- |
| N1 weight shuffle | Every connected pair; the multiset of synapse counts | Which pair has which count |
| N2 degree-preserving | Each neuron's out-degree, in-degree and out-strength | Partners and type structure |
| N3 cell-type block | As N2, plus edge and synapse counts between every pair of block labels. The label is the cell type, or the finest set label for untyped neurons (24% of neurons fall back to the super class) | Which neurons within the blocks are partners |
| N4 boundary | Every edge out of afferent neurons and every edge into efferent neurons, so a descending neuron's direct synapses onto effectors stay; N2's permutation for the rest (after Park 2026) | Interior multi-synaptic wiring |

**Draws:** 100 per family, numbered 0–99, each seeded by (5, family, draw). P1 used the same number. Self-loops and repeated pairs created by permutation are kept, as in P1; repeated pairs add in W.

**Baselines** (measured wiring only, `code/baselines.py`):
- **B1, hop distance:** the mean over a group's neurons of 1/h, where h is the fewest directed hops over edges with at least 5 synapses.
- **B2, output neuropil:** the fraction of the descending neuron's output synapses (v2 synapse table) in the neuropils that hold each group's motor neurons: ProNM-T1 and LNp_T1; MesoNM-T2 and LNp_T2; MetaNM-T3 and LNp_T3; WTct, WTct_UTct_T2, HTct and HTct_UTct_T3; NTct and NTct_UTct_T1; ABDNM and ANm. Other neuropils count towards no group.
- **B3, strongest single path:** the sum over a group's neurons of the largest product of rescaled weights along any one path. This is influence with every path except the strongest removed.

## 5. From profiles to class scores (`code/predict.py`)

1. **Group scores per neuron.** For each descending neuron, influence and B3 are summed raw over each group's neurons and then adjusted, max(0, ln(sum) + 24). B1 and B2 are used as they are.
2. **Unit profile.** A unit's profile is the mean over its neurons that are in the wiring.
3. **Standardising.** Each group's score is standardised with the mean and SD over the reference types: every BANC descending type with a neuron in the wiring (477 of 478), each weighted once, computed separately for every wiring and predictor. The reference set depends on no outcome. A group with no spread is dropped.
4. **Class score.** A class's score is the mean standardised score of its signature groups minus the mean over the other groups.

## 6. Endpoints and analysis (`code/metrics.py`, `code/analyse.py`)

**Eligible classes:** at least 3 units with that primary class and at least 3 without. Units whose class is not eligible stay in the analysis as negatives.

**Primary endpoint:** the macro-averaged one-vs-rest AUROC of M's class scores over the eligible classes. For each class, the AUROC is the probability that a unit of that class scores higher on it than a unit of another class, with ties counting one half. Chance is 0.5 whatever the class sizes, so the metric is base-rate free.

**Intervals:** 95% percentile intervals from 10,000 bootstrap resamples of units, stratified by primary class. Null draws are held fixed, as in P1. Seeds are fixed in `metrics.py`.

**Contrasts:**
- **Chance:** a one-sided permutation p over 10,000 permutations of the primary labels among units.
- **Each null family:** M minus the mean macro-AUROC over its draws, plus the number of draws at or above M (out of 100).
- **Each baseline:** M minus that baseline.

**Practical margin: 0.05 AUROC.**
- **Clearly above chance:** p < 0.05, the interval's lower end above 0.5, and the estimate at least 0.55.
- **Clearly above a comparator:** the interval of the difference excludes 0 and the difference is at least 0.05.
- **Within the margin:** the whole interval of the difference lies between −0.05 and +0.05.
- Anything else is **inconclusive**.

**Interpretation.** Each outcome is reported as found.
- Above N1: which pair has which synapse count matters.
- Above N2: partner identity matters beyond degree.
- Above N3: neuron-level wiring matters beyond type-level wiring.
- Above N4: multi-synaptic interior wiring adds to a descending neuron's direct effector synapses and the boundary.
- Above a baseline: influence adds to hop distance, output neuropil or the single strongest path.
- Within N3's margin but above N2: the predictive value sits in type-level wiring.

**Multiplicity.** The comparisons (chance, four null families, three baselines) are reported together, with no correction, as in P1. Conclusions rest on the pattern and the margin, not on any single p-value.

**Balanced accuracy** of the top-scoring eligible class is reported alongside, as a secondary endpoint (section 7).

## 7. Secondary and sensitivity analyses

Labelled secondary. None of them can turn a primary result around.
- **S1.** Per-class AUROC, and balanced accuracy of the top-scoring eligible class (chance is 1 over the number of eligible classes).
- **S2. Multi-label:** a unit counts as positive for every class reported for it.
- **S3.** Excluding descending types that BANC's Extended Data Fig. 5e used to choose its cut-off. The list is compiled after scoring, from that figure's legend and source list, by a reader who reads names only. `analyse.py` is then re-run with `--calibration` into a separate folder; only S3 differs.
- **S4.** High-confidence units only, with no conflicts.
- **S5.** Units whose primary class rests on a no-GAL4- or empty-split-controlled source (Tadres caveat).
- **S6.** Without units that rest only on Cande et al. 2018.
- **S7.** Grouping B (all efferent neurons by body part), with all contrasts.
- **Agreement check.** Cohen's κ between the sealed primary classes and the preliminary transcription in `notes/outcome-sources-survey-2026-10-18.md`, for the units in both. It is a reliability figure only; the sealed table is not changed.
- **Exploratory.** Whether units whose behaviour persists in headless flies (Braun et al., Feng et al.) are scored correctly more often than units whose behaviour needs the brain. This is descriptive only.

The agreement check and the exploratory comparison are not part of `analyse.py`. They are computed after the run from `results/unit_scores.csv` and the sealed table, exactly as described here.

## 8. Order of work, gates and stopping rules

1. **G1, outcomes sealed.** The blind extraction session seals `outcomes/` (`SEALED.sha256`). The primary run checks those digests before it starts, and no influence of a descending neuron is computed before then.
2. **G2, reproduction.** The run recomputes measured influence for all 1,318 descending neurons in the wiring. The largest difference from the published table must be at most 10⁻⁶ in adjusted influence. If it is larger, the run stops and the author is asked.
3. **G3, null invariants.** Every draw must keep what its family keeps (`run_primary.expected_check`). A draw that fails is left out and reported. If any draw 0 fails, the author is asked before analysis.
4. **G4, adequacy.** At least 20 measurable labelled units and at least 3 eligible classes. If this is not met, the endpoints are still computed but reported as descriptive only, with no confirmatory claim. No class is merged or redefined after the outcomes are seen.
5. **Run.** `run/run_all.sh` runs on one spot c7a machine: setup, data with hash checks, predictors (`code/run_primary.py`), then analysis (`code/analyse.py`). Null draws run in increasing order, interleaved across families. If the run stops early (spot loss or budget), the analysis uses every finished draw and reports how many each family has; a missing draw is never replaced by another draw number.
6. **Budget.** Stop at $10 of cloud spending for the primary run (expected under $1; section 9). Check afterwards that no machine is left running.
7. **After the run.** Any analysis not described here is new, labelled post hoc, and kept in separate files.

## 9. Compute and budget

From the pilot and the end-to-end check (`pilot/PILOT.md`):
- One complete influence recomputation on one null wiring, for 1,318 seeds, took 34.6 s on one core with 3.1 GB of memory. With its invariant check, a draw takes 50–57 s per worker.
- 400 draws on a c7a.16xlarge with 32 workers take about 12 minutes. Setup and download add about 5 minutes, and the baselines about 2.
- The analysis takes about 25 minutes, mostly the bootstrap contrasts against 100 draws (72 s each).

Expected cost is under $1. The cap is $10.

## 10. What the pilot checked (before this protocol was frozen)

The pilot reproduced BANC's published influence exactly, timed every step and checked all four null builders. It computed no influence for any descending neuron and scored nothing against behaviour; seeds were random non-descending neurons, and null draws were numbered 9000 and above. An end-to-end check of `run/run_all.sh --test` used pseudo-types made from non-descending neurons, random labels and draws 9100–9101. It ran from download to `analysis.json`, with gates G2 and G3 passing; as random labels should, it scored near chance. Details are in `pilot/PILOT.md`.

## 11. Weaknesses known in advance

- **Heterogeneous outcomes.** Different labs, preparations (free, tethered, headless), opsins, light levels and doses. DNp09, for example, evoked forward walking at one dose and freezing at another. The class scheme is coarse, and its body-part signatures are assumptions made before the test.
- **Linear, unsigned, steady-state influence.** An inhibitory descending neuron gets positive influence. A behaviour produced by a rhythm generator need not scale with steady-state influence.
- **Gaps in effector annotation.** The published table lacks 298 efferent neurons, so in grouping A the abdomen group has no abdominal motor neurons. Grouping B (S7) covers them.
- **One specimen** (BANC, female) against outcomes measured in other flies, often males (Cande et al.).
- **Selection.** Braun et al. chose their nine extra lines for extreme descending-to-descending connectivity in FAFB. BANC's authors used about 50 descending and ascending types with known functions to choose a cut-off; P5 uses no cut-off, and S3 removes those types.
- **Small n.** Perhaps 30–60 units. Intervals will be wide, and a 0.05 margin may be inconclusive against N3 and N1.
- **Not independent.** Units share circuits, and some map to families of BANC sub-types.
- **Partial blinding.** The protocol's author saw the outcome-source survey, including a rough transcription of Cande et al.'s Figure 6B, while writing the class scheme, but saw no wiring or influence of any descending neuron. The freeze is local, not an external preregistration.
- **Eigenvalue rule.** The measured wiring's largest eigenvalue is 1.0000, probably from a few neurons that get all their input from one another (not checked), so it is rescaled by 0.99. Null wirings vary (0.56–1.00 in the pilot), and those below 0.99 are not rescaled. This follows BANC's rule for each wiring; standardisation within each wiring removes any overall scale difference.
- **N3 labels.** A quarter of the wiring's neurons have no cell type and fall back to the super class, which makes N3 weaker for them.

## 12. Decisions and who made them

- **A language-model assistant** (the protocol session) proposed the design choices in sections 3–9 on 18 October 2026.
- **The author** was shown the key choices: outcome set and extraction rules, null families and draws, baselines, metric and margin, grouping A as primary with grouping B secondary, gates, and compute budget. At 17:57 on 18 October 2026 the author replied "Approved as drafted". No changes were asked for.
