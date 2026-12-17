# P5 pilot, 18 October 2026

Run before the protocol was frozen, as the study plan allowed: check that the pipeline runs on BANC, that it reproduces BANC's published influence, and how long one influence recomputation on one null wiring takes. **Nothing was scored against behaviour, and no influence value of any descending neuron was computed or written.** Reproduction and timing used random non-descending neurons as seeds, and null wirings used pilot draw numbers (9000 and 9001), never the primary run's draws 0–99.

## Where it ran

- A cloud machine, a c7a.4xlarge spot instance (16 cores, 32 GB) in us-east-1d at $0.318/h. It started at 17:26 and was terminated at about 17:40 (+0530). The cloud job tool's ledger puts its cost at $0.066, and its status check afterwards showed no machine left.
- All data were downloaded on the machine, from the public SJCABS bucket and Harvard Dataverse, not over the laptop's connection. Only the files in `out/` (under 150 kB in all) came back.
- Software: PETSc 3.26.0, SLEPc 3.26.0, petsc4py 3.26.0, slepc4py 3.26.0, Python 3.12.15, NumPy 2.5.4, SciPy 1.18.1, pandas 3.0.6 and pyarrow 25.0.0, all from conda-forge (`out/env-versions.txt`). ConnectomeInfluenceCalculator v0.4 came from Zenodo 17693838, and its MD5 and SHA-256 matched the record.
- Uploaded code: `pushed-sha256.txt` (step 1) and `pushed2-sha256.txt` (step 2). Scripts: `box/`.

## Data

- `banc_888_proofread_influence.sqlite`, `banc_888_meta.feather` and `influence_all_to_effector_subclass.parquet` matched the SHA-256 values recorded by the area's AWS pilot (`out/fetch-check.txt`).
- New this run: the Dataverse copy of the meta table, one all-to-all influence shard (`chunk_0100.parquet`, 1.14 GB) and the v2 enriched synapse table (17.1 GB). Their hashes are in `out/fetch-sha256.txt`.

## Results

**Wiring.** 1,679,101 edges have at least 5 synapses, among 138,215 neurons. The SQLite file's `norm` equals count / post_count rounded to 6 decimal places for 99.98% of these edges; the rest differ by 1×10⁻⁶ (rounding at the boundary). The measured matrix has largest real eigenvalue 1.0000, so BANC's rule rescales it by 0.99.

**Reproduction of BANC's published influence.** There were 30 random non-descending seeds from shard 100.
- Per target neuron, against the shard: largest difference in adjusted influence 3.4×10⁻¹².
- Per effector sub-class, against the published effector table: largest difference 1.4×10⁻¹² over 810 (seed, sub-class) pairs. The result was the same with either copy of the meta table.
- Solving once per wiring, rather than rebuilding the rescaled matrix for every seed as the package does, gave identical numbers (difference 0).

**Timing on the measured wiring.** Reading the wiring takes 8.2 s, and building W plus finding its eigenvalue 2.5 s. Each seed then takes a median of 0.020 s (3 GMRES iterations). The package's own per-seed call takes 0.43 s.

**Null builders** (pilot draw 9000; each kept what its family should keep):

| Family | Build s | W + eigenvalue s | Largest eigenvalue | Solve s per seed | Pairs kept | Self-loops | Repeated pairs | Median change in adjusted effector influence (30 or 5 non-descending seeds) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| N1 weight shuffle | 1.5 | 2.8 | 1.0000 | 0.025 | 100% | 0 | 0 | 0.40 |
| N2 degree-preserving | 2.0 | 2.7 | 0.9375 | 0.026 | 0.2% | 56 | 2,209 | 2.21 |
| N3 cell-type block | 4.1 | 3.0 | 0.7831 | 0.018 | 53.5% | 1,900 | 60,003 | 0.10 |
| N4 boundary | 3.5 | 3.3 | 1.0000 | 0.026 | 12.6% | 55 | 1,964 | 2.22 |

Every family kept out- and in-degree and the multiset of synapse counts. N2–N4 also kept out-strength, and N1 kept every connected pair. N3 kept the edge counts between every pair of block labels, and N4 kept every boundary edge.

**One complete recomputation on one null wiring** (step 2: N2, pilot draw 9001, 1,318 non-descending seeds, the number of descending neurons in the wiring): 34.6 s on one core. Of that, 2.1 s went on building the null, 2.7 s on W and its eigenvalue, and 29.9 s on solving and summing over effector groups. Peak memory was 3.1 GB, and the largest eigenvalue was 0.561. **So 400 null draws need about 4 core-hours, about 10 minutes on a 32-core machine.**

**Baselines.** Hop distance plus strongest path takes 0.06 s per seed. Reading the synapse table's presynaptic IDs and neuropils for 1,318 neurons takes 10.9 s (1,248,584 synapses); 1,313 of the neurons have output synapses.

**Scoring code** (synthetic labels and scores only): `metrics.summary`, `metrics.contrast` against 100 draws with 10,000 bootstrap resamples, and `metrics.permutation_p` all ran. They took 0.7 s, 72 s and 0.7 s.

## End-to-end code check (`endtoend/`, synthetic)

`run/run_all.sh --test` ran on a second cloud machine (c7a.8xlarge spot, 17:43–17:54, $0.103). It went from data download through `code/run_primary.py` to `code/analyse.py`.
- In place of descending neurons it used 1,318 random non-descending neurons in pseudo-types of two, with random labels (`run/synthetic_outcomes.py`), and null draws 9100–9101.
- Gate G2 passed: the recomputed influence matched the published table to 2.1×10⁻¹¹.
- All eight null draws passed gate G3.
- The predictor stage took 3 min 4 s (3.4 GB peak) and the analysis 1 min 2 s.
- As random labels should, the synthetic units scored near chance: macro-AUROC 0.566, 95% interval 0.487–0.645, permutation p = 0.10.
- Re-running the analysis with the final code (three small fixes made after the run) gave a byte-identical `analysis.json`.

Each null draw took 50–57 s per worker including its invariant check, with 8 workers in parallel. At that rate, 400 draws on 32 workers take about 12 minutes.

## Annotation facts used in the protocol

- BANC has 1,329 descending neurons (`super_class == "descending"`) in 478 types. 1,318 of them are in the wiring, and all are typed. `out/banc_dn_types.csv` lists each type's name, neuron counts, sides and its names in FAFB, MANC, the male CNS and the hemibrain. It holds no wiring or influence; it is the lookup for the blind outcome extraction.
- Of the 138,215 neurons in the wiring, the N3 block label is the cell type for 104,891. It falls back to the super class for 25,311 and to the cell class for 16, and 7,996 have no label.
- `flow`: 13,954 afferent, 1,014 efferent, 115,294 intrinsic and 7,953 unset.
- BANC's effector table covers 27 sub-classes of efferent neurons. **298 efferent neurons have no sub-class and are absent from it.** By `body_part_effector`, the efferent neurons are 260 abdomen, 141 front leg, 128 hind leg, 127 middle leg, 76 wing, 55 retrocerebral complex, 50 neck, 35 proboscis, 27 haltere, 26 pharynx and smaller groups. The table therefore includes no proboscis, pharynx or antennal motor neurons, and only 119 of the 260 abdominal efferents (neurosecretory, octopaminergic Dsx, PDF and strand neurons).
- The v2 synapse table has 155,247,357 rows and 65 neuropil labels, including the leg neuromeres (ProNM-T1, MesoNM-T2, MetaNM-T3), the tectulum parts (NTct, WTct, HTct, IntTct, LTct), and ABDNM and ANm.

## Not checked

- Influence on null wiring was not compared with anything; there is no expected value.
- The neuropil-to-effector-group table (PROTOCOL.md, section 4) was written after seeing only the global list of neuropil labels, not any neuron's output.
