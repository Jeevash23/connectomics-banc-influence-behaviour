# P5: BANC influence against descending-neuron behaviour, report

18 October 2026. This report gives P5's results under its frozen protocol, [PROTOCOL.md](PROTOCOL.md), frozen on 18 October 2026 with digests in `freeze.json`. The outcome table was sealed the same day by a separate assistant session that saw no wiring or influence data (`outcomes/SEALED.json`). Every number here comes from a saved output listed in section 9, and `scripts/check_report.py` checks each one against those files.

## Summary

BANC's published adjusted influence ranks the behaviour that activating a descending-neuron type evokes clearly above chance. Across 55 types in four eligible behaviour classes, the macro-averaged one-vs-rest AUROC is 0.711 (95% interval 0.614–0.801; permutation p = 0.0002; chance is 0.5).

- **Two null families remove most of that.** Both scramble which interior neurons a descending neuron reaches. Degree-preserving rewiring (N2) falls to a mean of 0.501, and boundary-preserving rewiring (N4) to 0.630. The measured wiring is clearly above both.
- **Two do not.** Rewiring that keeps cell-type-to-cell-type wiring (N3, mean 0.695) and shuffling synapse counts over the fixed connected pairs (N1, mean 0.722) are both within the 0.05 margin of the measured wiring. 97 of the 100 weight-shuffled draws score at or above it.
- **Simple baselines do about as well.** The single strongest path from each descending neuron scores 0.717, within the margin of full influence. Hop distance (0.694) and output neuropil (0.677) are not clearly worse; their comparisons are inconclusive.

So the information that predicts behaviour lies in which neuron types a descending neuron connects to, and the strongest single path already carries it. Neither the exact synapse counts nor the many weaker paths that influence sums over add to it.

One secondary analysis qualifies this. BANC's authors used 52 descending types with known functions to choose their influence cut-off. Leaving out the 35 units built from those types leaves 20 units, and they score at chance: 0.475 (0.353–0.621). Those 20 units rest mostly on one screen's coarse labels, so the drop may reflect label quality as much as the scores. Section 8 discusses this.

## 1. Question

BANC (Bates et al., Nature 2026) gives every neuron an "adjusted influence" onto each class of effector neuron. The score comes from a linear model of signal spread through the measured brain-and-nerve-cord wiring. Its authors checked it only against other wiring measures. P5 asks two questions:
1. Does a descending neuron's influence profile predict which behaviour activating that neuron evokes?
2. Does the measured wiring predict it better than null wirings that keep only some of its statistics, and better than simple wiring baselines?

## 2. Design

The full design is in PROTOCOL.md; this is a summary.

- **Predictor.** BANC's published effector table. For each neuron it gives the summed steady-state response of each effector sub-class in a linear model of the measured wiring, adjusted as max(0, ln + 24). The model uses edges with at least 5 synapses, weights equal to the fraction of the target's input, no signs, and a largest eigenvalue rescaled to at most 0.99.
- **From influence to behaviour classes.** Effector sub-classes are pooled into six groups: front leg, middle leg, hind leg, wing, neck and abdomen.
  - A unit's profile is the mean over its neurons, and each group is standardised across BANC's 477 descending types.
  - A behaviour class's score is the mean standardised influence on its signature groups minus the mean on the other groups. The signature for front-leg actions is the front leg, for walking all three leg pairs, and so on.
- **Null wirings.** Four families, 100 draws each. Each rewires the 1,679,101 edges that enter the influence computation, then recomputes weights by BANC's rule: N1 weight shuffle, N2 degree-preserving, N3 cell-type block, and N4 with the sensory and effector boundary kept.
- **Baselines** on the measured wiring: B1 hop distance, B2 output neuropil, B3 strongest single path.
- **Endpoint.** Macro-averaged one-vs-rest AUROC over classes with at least 3 units, where chance is 0.5. 95% intervals come from 10,000 bootstrap resamples, stratified by class. There is a permutation test against chance and a practical margin of 0.05.

## 3. Outcomes

The sealed table holds 73 units drawn from 35 sources and 255 line records.
- **Measurable and labelled:** 55 units. The other 18 were excluded:
  - 7 had no included class;
  - 5 had only uncertain records;
  - 4 had no BANC match;
  - 1 had neither an included class nor a BANC match;
  - 1 was ambiguous.
- **Primary classes:** all legs 27, front legs 12, wings 7, abdomen 6, take-off 2, hind legs 1, neck 0.
- **Eligible classes:** four, with at least 3 units each (all legs, front legs, wings, abdomen). The take-off and hind-leg units stay in the analysis as negatives.
- **Confidence:**
  - 18 units are high-confidence;
  - 24 have a conflict between sources;
  - 24 rest on a source with a no-GAL4 or empty-split control.

## 4. Gates

- **G1, outcome seal.** The seal was checked on the laptop and again on the AWS machine before the run, and all 3 sealed files matched. The 17 frozen files were unchanged.
- **G2, reproduction.** The recomputed measured influence of all 1,318 descending neurons in the wiring matches BANC's published table to within 1.7×10⁻¹¹ in adjusted influence. The tolerance was 10⁻⁶.
- **G3, null invariants.** All 400 null draws kept what their family keeps; none failed.
  - N1 kept 100% of connected pairs. N2 kept 0.2% of pairs, N3 53.4–53.5% and N4 12.6%.
  - Largest eigenvalues were 1.00 for every N1 and N4 draw, 0.56–0.70 for N2 and 0.78–1.00 for N3.
- **G4, adequacy.** 55 units and 4 eligible classes, so the gate is met.

## 5. Primary results

**Measured influence.** Macro-AUROC is 0.711 (95% interval 0.614–0.801), and the permutation p against chance is 0.0002, so it is clearly above chance.
- Per-class AUROC: all legs 0.550, front legs 0.698, wings 0.723, abdomen 0.874.
- Balanced accuracy of the top-scoring class is 0.512. Chance here is 0.25.

**Against the null families.** Columns: the family's mean macro-AUROC over 100 draws, with its range; the measured value minus that mean, with its 95% interval; the number of draws at or above the measured wiring; and the verdict under the protocol's rules.

| Family | Null mean (range) | Measured − null [95% interval] | Draws ≥ measured | Verdict |
| --- | --- | --- | --- | --- |
| N1 weight shuffle | 0.722 (0.701–0.734) | −0.011 [−0.034, +0.008] | 97 | within margin |
| N2 degree-preserving | 0.501 (0.374–0.606) | +0.210 [+0.113, +0.300] | 0 | clearly above |
| N3 cell-type block | 0.695 (0.687–0.699) | +0.017 [+0.002, +0.035] | 0 | within margin |
| N4 boundary | 0.630 (0.575–0.676) | +0.081 [+0.011, +0.156] | 0 | clearly above |

**Against the baselines:**

| Baseline | Macro-AUROC [95% interval] | Measured − baseline [95% interval] | Verdict |
| --- | --- | --- | --- |
| B1 hop distance | 0.694 [0.583, 0.792] | +0.017 [−0.020, +0.056] | inconclusive |
| B2 output neuropil | 0.677 [0.556, 0.786] | +0.034 [−0.043, +0.129] | inconclusive |
| B3 strongest single path | 0.717 [0.614, 0.811] | −0.006 [−0.026, +0.014] | within margin |

**The protocol's predictions, as found:**
- **P5-H1 (above chance):** met.
- **P5-H2 (clearly above N2 and N4):** met.
- **P5-H3 (N1, uncertain beforehand):** within the margin. The measured wiring is no better than the same pairs with shuffled synapse counts.
- **P5-H4 (within the margin of N3):** met. Every N3 draw scores below the measured wiring, but by less than the margin.
- **P5-H5 (clearly above hop distance and output neuropil):** not met. Both comparisons are inconclusive, and the strongest single path is within the margin.

Under the protocol's interpretation rules, the predictive value sits in type-level wiring: the measured wiring is within N3's margin but above N2. Multi-synaptic interior wiring adds to a descending neuron's direct effector synapses and the boundary, since the measured wiring is clearly above N4. Which pair carries which synapse count does not matter here, since the measured wiring is within N1's margin.

## 6. Secondary analyses

Secondary results are labelled as such and cannot turn the primary result around.

- **S1.** Per-class AUROCs and balanced accuracy are given in section 5.
- **S2, multi-label** (a unit is positive for every class reported for it): 0.703 (0.616–0.791) over 5 eligible classes.
- **S3–S6, subsets of units.** Columns are measured minus each null family's mean, with 95% intervals.

| Analysis | Units | Classes | Measured macro-AUROC | vs N1 | vs N2 | vs N3 | vs N4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S3 without BANC's cut-off types | 20 | 2 | 0.475 [0.353, 0.621] | +0.015 [−0.031, +0.070] | −0.048 [−0.173, +0.094] | +0.016 [−0.009, +0.067] | −0.040 [−0.097, +0.016] |
| S4 high-confidence, no conflict | 13 | 2 | 0.798 [0.631, 0.964] | −0.014 [−0.091, +0.065] | +0.296 [+0.137, +0.439] | −0.013 [−0.099, +0.048] | +0.053 [−0.085, +0.162] |
| S5 no-GAL4-controlled source | 24 | 4 | 0.790 [0.621, 0.921] | −0.008 [−0.039, +0.019] | +0.290 [+0.123, +0.419] | +0.008 [−0.025, +0.039] | +0.134 [+0.029, +0.237] |
| S6 not resting only on Cande et al. | 48 | 4 | 0.722 [0.618, 0.813] | −0.010 [−0.034, +0.009] | +0.219 [+0.115, +0.311] | +0.015 [−0.000, +0.035] | +0.089 [+0.018, +0.165] |

- **S3.** The list is the 52 descending types named in BANC's Extended Data Fig. 5e legend. Four legend names were matched to BANC sub-types by the same correspondence the sealed table uses (`results/s3_calibration/SOURCE.md`), giving 63 BANC types. Removing every unit built from them leaves 20 units. Only all legs and front legs remain eligible (per-class AUROC 0.341 and 0.609), and every null comparison is inconclusive.
  - **What the 20 remaining units rest on:** 18 of them cite Cande et al. 2018, and 6 rest on it alone. Only 2 are high-confidence, against 16 of the 35 units removed.
- **S4.** Too few units remain for most comparisons. The measured wiring is clearly above N2 only.
- **S5 (Tadres caveat) and S6.** Both keep the primary pattern: within the margin of N1 and N3, clearly above N2 and N4.
- **S7, grouping B** (all efferent neurons by body part, including the 298 without a sub-class).
  - Measured macro-AUROC is 0.711 (0.620–0.793), permutation p = 0.0001. The abdomen class rises to 0.949.
  - Against the nulls:
    - N1: −0.013 [−0.036, +0.004], within the margin.
    - N2: +0.210 [+0.119, +0.293], clearly above.
    - N3: +0.008 [−0.004, +0.023], within the margin.
    - N4: +0.066 [+0.000, +0.140]. This is clearly above by the rule, but the interval's lower end is 0.000 to three decimals.
  - Against the baselines:
    - hop distance: −0.021 [−0.064, +0.018], inconclusive;
    - output neuropil: +0.034 [−0.037, +0.124], inconclusive;
    - strongest path: −0.014 [−0.032, +0.004], within the margin.

## 7. Agreement check and headless comparison

**Agreement.** The preliminary transcription gives classes record by record, not one primary class per unit. The check (`scripts/followups.py`) therefore compares the two transcriptions record by record for the two screens they share.
- Braun et al. 2024: 17 records. Cande et al. 2018 Figure 6B: 38 records, after leaving out 9 that the sealed table marks uncertain.
- They agree on all 55 (κ = 1.00).
- Both transcriptions read the same figure groupings, so this shows the transcription is reproducible. It does not test the class scheme.

**Headless comparison (descriptive).** Braun et al. tested some lines in headless flies as well as intact ones. Among the units whose behaviour persisted without the brain, influence's top class was right for 3 of 5. Among those whose behaviour was lost, it was right for 4 of 7. Too few units to tell the groups apart.

## 8. What the results mean, and what they do not

- **Influence carries real information about behaviour, at the coarse level of body parts.** The abdomen and wing classes are scored best. The all-legs class, the largest, is scored worst (0.550): its signature, influence on all three leg pairs together, separates walking units poorly from the rest.
- **The information is type-level and path-level, much as P1 found for neural activity.** The measured wiring beats rewiring that scrambles partners (N2, N4), but not rewiring that keeps type-to-type wiring (N3) or that only reshuffles synapse counts (N1). The single strongest path matches full influence.
- **The S3 result is the main caveat.** The above-chance score depends on the 35 units built from types BANC's authors used to choose their cut-off.
  - P5 uses no cut-off, and the scores were not fitted to those types. But those are also the best-studied descending neurons: 16 of the 35 are high-confidence, against 2 of the 20 that remain.
  - Two explanations fit and cannot be separated here. The remaining units' screen labels (mostly Cande et al.'s locomotion and reaching classes) may be too noisy. Or influence may predict behaviour only for neurons with strong, specific effector output, which are the ones studied in depth.
- **The weight shuffle result needs care.** BANC's weights are input fractions, recomputed after the shuffle, so N1 keeps each target's set of inputs and changes only their relative sizes. A coarse readout over body-part groups may not be sensitive to that.
- **Limits stated in advance** (PROTOCOL.md, section 11) apply:
  - mixed preparations and labs;
  - linear, unsigned, steady-state influence;
  - one female specimen against outcomes often measured in males;
  - selection of the Braun et al. lines;
  - small, non-independent units;
  - partial blinding of the protocol author, who saw the outcome survey but no influence values.

## 9. Files, compute and cost

- **Predictors** (from `code/run_primary.py`, on the frozen code; upload hashes in `results/pushed-sha256.txt`):
  - `results/predictors/`: neurons, published and recomputed measured profiles, baselines, `run.json` (gates G2 and G3) and one JSON record per null draw (400);
  - 208 of the 400 per-draw profile files;
  - `nulls_parquet_sha256.txt`, the SHA-256 of all 400 profile files.
- **Analysis:** `results/analysis.json` and `results/unit_scores.csv` (from `code/analyse.py`). `results/s3_calibration/` holds the S3 re-run, the list and its source note. The re-run's primary and other secondary results are identical to the main run's.
- **Follow-ups:** `results/followups.json` (from `scripts/followups.py`): agreement, headless comparison and S3 composition.
- **Compute:** one c7a.16xlarge spot machine for 1.04 h, at a cost of $0.983 by the cloud job tool's ledger (`results/aws_costs.json`). With the pilot ($0.066) and the end-to-end check ($0.103), P5 has cost $1.152.
  - The machine was terminated afterwards, and the tool's status check showed no P5 machine left.
- **Laptop data:** about 37 MB came back. The other 192 per-draw profile files (about 32 MB) were left on the machine, to stay within the author's limit on metered downloads, and were deleted with it.
  - The analysis had already used all 400 on the machine.
  - The frozen code, fixed seeds and hash-checked data regenerate them, and their saved SHA-256 values can check a regeneration.
