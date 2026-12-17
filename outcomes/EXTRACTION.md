# P5 blind outcome extraction: instructions

These instructions are part of P5's frozen protocol (PROTOCOL.md, section 3). They are for a separate assistant session started by the coordinating assistant (the blind outcome session). That session builds the table of behaviours evoked by activating descending neurons, then seals it, before anyone computes or looks at influence for a descending neuron.

## 1. Blinding rules

Do not open, query or compute any of the following:
- Any BANC influence file: `influence_*.parquet`, the `all_to_all` shards, or anything under `P5-banc-influence-vs-behaviour/results/`.
- BANC paper figures and Extended Data figures; Supplementary Data 6, 7 and 9; the meta columns `cluster`, `manual_cluster`, `super_cluster`, `cns_network`, `cell_function`, `cell_function_detailed` and `seed_*`.
- Braun et al. 2024 Supplementary Table 8, Sheets 1–3 and 6 (connectome-derived). Sheet 5 may be used only as a list of pointers to primary papers, never as an outcome source.
- Wiring-based predictions of descending-neuron function: Berg et al. 2025/2026 maximum-flow results; Cheong et al.'s MANC wiring-versus-phenotype discussion (its name tables may be used); Stürner et al.'s predicted functions; the GitHub repository shreyansatvik/fly-brain-to-body-drosophila-descending-neurons.
- `P5-banc-influence-vs-behaviour/notes/`, which holds an earlier, unsealed transcription. It is kept for an agreement check after sealing, and the check only works if you have not seen it.

Do not compute anything from wiring. The only BANC file you need is `outcomes/banc_dn_types.csv`: names and neuron counts only. Ask the author before any laptop download over about 50 MB.

## 2. Sources

Record every activation experiment, optogenetic or thermogenetic, on identified descending neurons in adult *Drosophila melanogaster* that reports the behaviour evoked. Start with these:

**Screens**
- `Braun2024`: Braun, Hurtak, Wang-Chen and Ramdya, Nature 630:686 (2024), PMC11186778. Main Figs 4–5; Extended Data Figs 1, 5 and 6; Supplementary Tables 2, 4 and 5. Use intact flies for the line's main behaviour. Record headless results in the `headless` field. The five lines excluded for no phenotype (Web, DNp24, DNg30, DNb01, DNg16) are recorded with class `none`.
- `Cande2018`: Cande et al., eLife 7:e34275 (2018). Figure 6B (per-type density maps grouped by phenotype) and the text; Figures 2 and 4 for named examples. Line-to-type assignments follow Namiki et al., eLife 7:e34272 (2018). Panels too faint to call are recorded as `uncertain` and are not used.
- `Namiki2022`: Namiki et al., Curr Biol 32:1189 (2022). Tethered-flight wingbeat-amplitude screen, Fig. 1 and Table S1.

**Studies of one or a few types** (tag each with first author and year, for example `Bidaye2014`): Bidaye et al. 2014 (MDN); Feng et al. 2020 (MDN, headless); Sen et al. 2017 (MDN, unilateral); Bidaye et al. 2020 (DNp09); Zacarias et al. 2018 (DNp09); Hampel et al. 2015 (aDN1, aDN2); Yang et al. 2024 (DNa02, DNg13); Rayshubskiy et al. 2025 (DNa02, DNa01); Guo, Zhang and Simpson 2022 (DNg11, DNg12); Wang et al. 2020 (oviDN); Lima and Miesenböck 2005, von Reyn et al. 2014 and Dombrovski et al. 2023 (giant fibre DNp01, DNp02, DNp04, DNp11); Ache et al. 2019 (DNp07, DNp10); Ros, Omoto and Dickinson 2024 (DNae014, DNb01); von Philipsborn et al. 2011 (pIP10); McKellar et al. 2019 (aSP22/DNa12); Huoviala et al. 2020 (DNp42); Sterne et al. 2021 (Mute); Croke et al. 2025 (DNp03); Liessem, Dahlhoff et al. 2026; Dallmann et al. 2026; Sapkal et al. 2026; Cao and Anderson 2026.

**Further search.** Run up to 15 further searches for activation results not listed above, especially neck and head-movement descending neurons and any 2025–2026 screen. List every query in the log. Add a source only if it reports an activation experiment.

Use primary text, figures and tables. Where a full text cannot be reached, an abstract may be used only if it states the evoked behaviour explicitly; mark such records `abstract_only`.

## 3. One record per line and source (`lines.csv`)

| Column | Content |
| --- | --- |
| `source` | Tag as above |
| `dn_name` | Descending-neuron name as written in the source |
| `line` | Driver line ID, or the method if no line (for example, current injection) |
| `n_dn_types` | Number of descending-neuron types the line labels (from the source, Namiki 2018 or Zung et al. 2025); `>1` if several |
| `method` | CsChrimson, Chrimson, ReaChR, TrpA1, P2X2, current, other |
| `prep` | `free` (freely moving, any behaviour possible), `ball` (tethered on a ball or other substrate), `flight` (tethered flight), `headless` |
| `control` | `no_gal4`, `empty_split`, `no_retinal`, `parental`, `none`, `unknown` |
| `behaviour_text` | The evoked behaviour, at most 15 words, close to the source's wording |
| `class` | From the dictionary in section 4 |
| `role` | `main`, `secondary` or `weak` |
| `where` | Figure, table or page |
| `access` | `full_text` or `abstract_only` |
| `headless` | `persisted`, `lost` or blank (Braun2024 and Feng2020) |
| `notes` | Anything a reader needs to check the record |

## 4. Behaviour classes (frozen)

| Class | Behaviours included |
| --- | --- |
| `all_legs` | Walking forward or backward; turning in place or while walking; running; changes in walking speed or stride; Cande's fast, slow and broad locomotion; landing-like extension of all legs; whole-body leaning |
| `front_legs` | Head, eye, antennal or proboscis grooming by the front legs; front-leg rubbing; anterior reaching or other anterior-directed front-leg movements; front-leg lifting |
| `hind_legs` | Abdomen, wing, genital or other posterior grooming by the hind legs; hind-leg rubbing |
| `wings` | Wing extension, flicking or vibration (including song); changes in wingbeat amplitude or frequency; flight saccades or steering in flight; flight starting without a jump |
| `takeoff` | Escape take-off; jumping |
| `abdomen` | Abdomen bending, curling, dipping or vibration; ovipositor extension or extrusion; egg deposition |
| `neck` | Head turning, pitching or rolling |
| *ambiguous* `wing_abdomen` | Cande's "wing and abdomen movements" when the source names no more specific behaviour for that type |
| *excluded* `still` | Freezing, stopping, halting, slowing to rest, Cande's "slow/still" |
| *excluded* `proboscis` | Proboscis extension and feeding movements (BANC's effector table has no proboscis effectors) |
| *excluded* `none` | No phenotype reported |
| *excluded* `other` | Anything that fits no class above |

A behaviour sequence (for example aSP22: proboscis extension, then abdomen bending, then front-leg lifting) is classed by the component the source calls the main effect. If the source names none, use the first movement in an included class, and set `role` to `main` only for that one.

## 5. From records to one row per unit (`dn_outcomes.csv`)

A **unit** is a descending-neuron type as the literature names it (for example "MDN", "oviDN", "DNg12").

1. **Single-type lines only.** Records from lines with `n_dn_types > 1` are kept in `lines.csv` but play no part in the steps below.
2. **One vote per source.** For each unit, each source votes the class of its `main` behaviour. If a source's single-type lines disagree, it votes the class held by the majority of those lines; a tie makes its vote `ambiguous`. Records marked `uncertain` are not votes.
3. **Free-moving sources decide first.** Among votes from `free` preparations that name an included class, the class with the most votes is the primary class. Where included classes tie, a single-type study outranks a screen. If they still tie, the unit is a `conflict` and is left out of the primary analysis.
4. **Otherwise restricted preparations decide** (`ball`, `flight`, `headless`), by the same rule.
5. **Ambiguous votes.** A `wing_abdomen` vote from Cande2018 becomes `hind_legs` or `abdomen` (or `wings`) if the same source's text names that specific behaviour for the type. Otherwise it is resolved only by a vote from another source for `wings`, `abdomen` or `hind_legs`. A unit left only with ambiguous votes is excluded with reason `ambiguous`.
6. **Votes for excluded classes** (`still`, `proboscis`, `none`, `other`) never set the primary class. Any such vote for a unit that also has an included primary class sets `conflict = True`, as does a disagreement between included classes that step 3 or 4 had to settle.
7. **Other columns.**
   - `classes_any`: every included class reported for the unit as main or secondary, by any source.
   - `high_confidence`: `True` if at least two sources agree on the primary class with no conflict, or if one single-type, free-moving study with a `no_gal4` or `empty_split` control supports it.
   - `no_gal4_control`: `True` if any source supporting the primary class used a `no_gal4` or `empty_split` control. This is the Tadres et al. 2025 caveat on leaky Chrimson: no-retinal controls do not cover it.
   - `sources`: tags joined by `;`.
   - `headless`: from Braun2024 or Feng2020 where tested.

## 6. Matching units to BANC types

Use `outcomes/banc_dn_types.csv`, in this order:
1. Exact match to the BANC `cell_type`.
2. A BANC type whose FAFB, male CNS, MANC or hemibrain name equals the literature name.
3. A published synonym: VFB/FlyBase, Namiki et al. 2018, Stürner et al. 2025 name tables, or Braun2024 Methods. Known examples: MDN = DNp50; aDN1 = DNge197 (also DNg62, DNfl008); aDN2 = DNge078; Mute = DNge172; Web = DNg74; giant fibre = DNp01; P9 = DNp09.

If the literature type corresponds to several BANC sub-types (for example oviDN to oviDNa_a, oviDNa_b and oviDNb, or DNg12 to DNg12_a … DNg12_e), list the sub-types that the source's line is described as labelling. If the source does not say, list all of them.

Record `match_method` (`exact`, `cross_dataset`, `synonym`, `family`) and `match_confidence` (`high` or `uncertain`). A unit matched with `uncertain` confidence, or not found, is excluded with reason `no_banc_match`. Join several BANC types with `;` in `banc_types`.

`dn_outcomes.csv` columns: `unit`, `banc_types`, `match_method`, `match_confidence`, `primary_class`, `classes_any`, `sources`, `n_sources`, `prep_of_primary`, `conflict`, `high_confidence`, `no_gal4_control`, `headless`, `exclusion_reason`. Excluded units keep their row, with `primary_class = excluded`.

## 7. Seal and report

1. Write `outcomes/EXTRACTION-LOG.md`: the sources read, with how each was accessed; every search query; every judgement call (one line each); and sources that could not be reached.
2. Run `sha256sum lines.csv dn_outcomes.csv EXTRACTION-LOG.md > SEALED.sha256` in `outcomes/`, then write `SEALED.json` with the time and the counts per primary class.
3. After sealing, these files are not edited. A later correction is a new, dated file, and the primary run uses the sealed version.
4. Report to the coordinating assistant: the counts of units by primary class, how many are excluded and why, and whether gate G4 is met (at least 20 measurable labelled units and at least 3 classes with at least 3 units each).
