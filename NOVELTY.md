# P5 novelty check

Checked on 18 October 2026, covering roughly April 2025 to October 2026. This extends the area survey of the same date (`../_research-2026-10-18/C-novelty-and-gaps.md`, P5 entry), which ran out of search budget before the P5 searches were finished. No data files were downloaded for this check, and no influence value of any neuron was opened. The working notes, with every query, are kept outside the project (scratchpad file `novelty-findings.md`); this file is the record.

Tags: [primary] means the full text, an abstract page or a repository README was read; [snippet] means search-result text only.

## Verdict

1. **Nothing found does what P5 proposes.** No paper, preprint or public repository scores BANC adjusted influence, or any other wiring-derived influence, effectome or path measure, against the behaviour evoked by activating descending neurons (Cande et al. 2018, Braun et al. 2024 or others), and none compares the measured wiring with null-rewired wiring on that task.
2. **BANC's own checks are computational, plus one qualitative calibration.** The Nature paper (read in full through Europe PMC, PMC13518251) checks influence against layer counts in FAFB (R² = 0.94, n = 94,278 pairs), against cascade output, and on direct against indirect pairs. Extended Data Fig. 5d shows four descending or ascending neurons whose above-cut-off effector influences are "compatible with the cell's function". Extended Data Fig. 5e chooses that cut-off at the elbow of a cumulative distribution over about 50 descending and ascending types with functions from the literature; the sources include Braun et al. 2024 (DNb02, DNg14, DNge172), Sapkal et al. 2024, Bidaye et al. 2020, Yang et al. 2024 and Pugliese et al. 2025. The paper has no null connectome, and its analysis repository has no shuffle or rewiring code. Its authors write that the scores are "no substitute for experiments".
3. **The closest partial overlap is Berg et al. (male CNS; bioRxiv October 2025, Cell 2026).** They compute maximum flow from each sensory modality to each motor domain for clusters of neck-connective types and score it against literature behaviour categories through hand-built compatibility rules (ROC AUC 0.84). It differs from P5 in the measure (maximum flow, not influence), the unit (clusters, not types), the outcomes (literature descriptions, not activation results), the specimen (male CNS, not BANC) and the absence of any null.
4. **Null-wiring controls against behaviour-linked outputs exist, but not for this task.** Shiu et al. 2024 (one weight shuffle, feeding output), An 2026 (degree-preserving rewiring and weight shuffles on the Shiu model), Özdil et al. 2026 (shuffled adjacency fitted antennal-grooming kinematics as well as the real wiring), Guan et al. 2026 (six null families for leg circuits) and Park 2026 (sensory-motor boundary-preserving nulls) are methodological precedents. Park 2026 is the direct precedent for P5's boundary null, as it was for P1's.
5. **Risk to novelty is low to moderate.** The likeliest competitor is a BANC or male-CNS follow-up that extends literature-based scoring of the Berg type. Indexing of very recent preprints is incomplete, so a preprint from the last few weeks could have been missed.

## What this means for the protocol

- P5 does not use BANC's high-influence cut-off. It scores the continuous adjusted influence.
- About 50 descending and ascending types were looked at by the BANC authors when they chose the cut-off. The scores themselves were not tuned on them, but a sensitivity analysis leaves out the descending types named in that check (PROTOCOL.md, section 7).
- The related-work paragraph of any write-up should cite Berg et al., Shiu et al., An, Özdil et al., Guan et al. and Park.

## Items found

### BANC and its influence code

- **Bates, Phelps, Kim, Yang et al. "Distributed control circuits across a brain-and-cord connectome." Nature (2026), doi:10.1038/s41586-026-10735-w; bioRxiv 10.1101/2025.07.31.667571** [primary: full text through Europe PMC]. The source of the scores. Validation as in point 2 of the verdict. Overlaps partially: the behavioural check is qualitative, used to choose a cut-off, with no null.
- **ConnectomeInfluenceCalculator v0.4** (Ajabi, Bates and Drugowitsch; Zenodo 17693838, BSD-3-Clause) [primary: code read]. The package computes influence as the steady state of τ dr/dt = −r + W̃r + s, where W̃ is the connectivity matrix with each entry the fraction of the target's input synapses from the source, edges under 5 synapses dropped, unsigned by default, and rescaled so that its largest real eigenvalue is at most 0.99. No behavioural validation. Does not overlap.
- **bancpipeline** (Zenodo 20350571; code read from the Dataverse copy) [primary]. The build script uses exactly the sqlite file in the public bucket (`banc_888_proofread_influence.sqlite`), with count_thresh 5 and signed = FALSE. The aggregator sums raw influence over each effector sub-class, defined as neurons with `flow == "efferent"` and a `cell_sub_class`. Adjusted influence is max(0, ln(raw) + 24), applied after summing (Dataverse `influence_README.md`). Does not overlap; it fixes how P5 must recompute influence.
- **Papers citing BANC.** OpenAlex lists 29 citing works and Europe PMC 31 across the two records. All titles and abstracts were screened. Most are single-circuit experimental papers that use BANC wiring. None scores influence against perturbation outcomes. One title could not be checked: Kophs et al. 2026, "Motor control of the Drosophila antennae".

### Other wiring measures scored against behaviour or perturbation in the fly

- **Berg, Beckett, Costa, Schlegel et al. "Sexual dimorphism in the complete connectome of the Drosophila male central nervous system." bioRxiv 10.1101/2025.10.09.680999; Cell (2026), doi:10.1016/j.cell.2026.08.015** [primary: first 300k of 466k characters of the bioRxiv text]. As in point 3 of the verdict. Overlaps partially.
- **Pugliese, Chou, Abe, Turcu, Lancaster, Tuthill and Brunton. "Connectome simulations identify a central pattern generator circuit for fly walking." bioRxiv 10.1101/2025.09.12.675944** [primary: first 100k characters of v1]. A simulated one-at-a-time activation screen of descending neurons on MANC, scored on leg rhythm, with the authors' own optogenetic test of DNb08. Not scored against Cande or Braun; the only perturbation of the weights is additive noise. Overlaps partially.
- **Shreyansatvik, "fly-brain-to-body-drosophila-descending-neurons"** (GitHub) [primary: README]. Male-CNS "reach" (signed path products up to three hops) against seven well-known descending neurons by body area: 5 of 7. No null. Overlaps partially, but it is small and informal.
- **Özdil, Arreguit, Scherrer, Hurtak, Ijspeert and Ramdya. "Centralized brain networks controlling antennal grooming coordination." Nature Communications (2026), doi:10.1038/s41467-026-72152-x** [primary: full text searched]. A FlyWire-constrained network trained on grooming kinematics, with shuffled adjacency matrices (transmitter identity and hemispheric symmetry kept) that fitted as well as the real wiring. Overlaps partially in method: one behaviour, a trained model, not influence.
- **Shiu et al. "A Drosophila computational brain model reveals sensorimotor processing." Nature 634 (2024)** [primary for the shuffle]. 100 weight shuffles; sugar-to-MN9 activation in all real-wiring runs against 1 of 100 shuffled runs. Before the window; P1 covers it.
- **An, D. "How sparse can a fly-brain model be?" bioRxiv 10.64898/2026.09.19.752860** [primary: abstract]. Six edge operators on the Shiu model, including degree-preserving rewiring and weight shuffling, against three behaviour-linked outputs. Overlaps partially in method only.
- **Cheong, Eichler, Stürner et al. "Organization of circuits linking descending input to motor output in the Drosophila Male Adult Nerve Cord connectome." eLife (2026), doi:10.7554/eLife.96084** [primary: full text searched]. Checks, neuron by neuron and qualitatively, whether MANC wiring fits Cande et al.'s phenotypes (DNa01, DNa02, DNg13 and others). No scoring, no null. Does not overlap, but it is a resource for mapping outcomes to motor targets.
- **Stürner et al. "Comparative connectomics of Drosophila descending and ascending neurons." Nature (2025)** [primary: full text searched]. Predicts descending-neuron functions qualitatively from sensory-input clusters. No scoring, no null. Does not overlap.
- **Yin, Hoeller, Mathiasen, Tsang, Charrier and Cardona. "The Connectome Interpreter Toolkit." bioRxiv 10.1101/2025.09.29.679410** [primary: first 100k characters]. Effective connectivity as summed path products, with signed variants. No validation against perturbation data and no null. Does not overlap. (The area survey listed Jefferis as an author; the page does not.)
- **Pospisil et al. "The fly connectome reveals a path to the effectome." Nature (2024)** [snippet]. Validated in simulation only; no experimental test found from 2025–2026. Does not overlap.
- **Hoeller, Zhao, Nern et al., visual pathways (Cell 2026)**; **Xie et al., arXiv 2512.06934**; **Currier and Clandinin, Cell (2025)** [abstracts or snippets]. Path-based predictions against visual physiology, without nulls. Do not overlap; useful framing.
- **Ceballos et al., iScience (2026)**; **Croke et al., Current Biology (2025)**; **Dallmann et al., bioRxiv 2026**; **Sapkal et al., bioRxiv 2026**; **Liessem, Dahlhoff et al., Current Biology (2026)**; **Cao and Anderson, Current Biology (2026)** [abstracts]. Connectome-guided single-circuit studies of descending neurons. No influence scoring across types and no null. None overlaps, but several are possible outcome sources (PROTOCOL.md, section 3).
- **Zung, Namiki, Meissner, Cheong et al. "An updated catalogue of split-GAL4 driver lines for descending neurons." eLife (2025), doi:10.7554/eLife.107450** [abstract]. 806 lines covering 190 descending types, anatomy only. Does not overlap; a resource for matching lines to types.
- **Tadres et al. "An essential experimental control for functional connectivity mapping with optogenetics." Genetics (2025), doi:10.1093/genetics/iyaf174** [abstract]. Leaky Chrimson expression gives false functional connections without a GAL4 driver. Does not overlap; it bears on how P5 treats activation outcomes (PROTOCOL.md, section 3).

### Null-wiring preprints of 2026 (method context only)

- **Park, G. arXiv 2609.39248.** Boundary-preserving rewiring (sensory output and motor input kept) changes an evolutionary connectome comparison. Direct precedent for the boundary null.
- **Guan, Zhao, Zhang, Lyu and Chen. arXiv 2609.38665.** Leg circuits from two nerve-cord connectomes against six increasingly strict null families: rhythm is generic, antagonist coordination is specific to the measured wiring.
- **Therianos, S. arXiv 2606.17745.** A linear rate operator on the larval connectome against degree-and-weight-matched and cell-class-preserving nulls; no behaviour. Conceptually close to influence on null wiring.
- **Kopel, E. arXiv 2609.33054.** A pre-registered spectral analysis of the male CNS; a precedent for pre-registration in connectome analysis.
- **Dhiman (arXiv 2604.04033), Correig-Fraga et al. (arXiv 2610.10023), Zhou and Hasler (bioRxiv 2026), Jin et al. (arXiv 2602.17997), Aryawijaya (Preprints.org 2026).** Apparent advantages of measured wiring shrink or vanish under stricter nulls. None scores descending-neuron behaviour.

## Searches run

- 22 web searches, listed with their exact wording in the working notes. Topics: BANC adjusted influence against behaviour; the influence calculator; Pugliese's simulated screen; Berg et al.; descending-neuron activation screens of 2025–2026; optogenetic functional connectivity against connectome predictions; shuffled or rewired connectomes against behaviour; effectome tests; Kophs et al.; Cheong et al.; re-analyses of Cande et al.
- Citation sets (OpenAlex, citing works since 1 March 2025, all screened): BANC 29 (all dates), Cande et al. 2018 25, Braun et al. 2024 30, Pospisil et al. 2024 27, Stürner et al. 2025 38, Pugliese et al. 10, Connectome Interpreter 2. OpenAlex coverage looked incomplete.
- Europe PMC: citations of both BANC records (10 and 21), and five structured searches limited to 1 April 2025 – 18 October 2026, preprints included (45, 41, 10, 3 and 27 hits; all titles screened).
- arXiv API: five queries (0, 11, 1, 0 and 1 hits).
- GitHub: 13 repository searches, and code searches in htem/BANC-project (shuffle 0, rewire 0, Cande 0).

## Not verified

- BANC's Supplementary Information (login wall and CAPTCHA); the Extended Data figure images were not viewed, which also keeps the protocol's author blind to the descending neurons' influence values. The Extended Data Fig. 5e source list comes from its legend.
- The last third of Berg et al. (literature sources and the exact ROC procedure) and the published Cell version.
- Later versions of Pugliese et al.
- Kophs et al. 2026 and Matsliah et al. 2026 (both cite BANC; no full record or abstract reached).
- Very recent bioRxiv preprints (10.64898 DOIs) are indexed incompletely; Google Scholar was not used.
