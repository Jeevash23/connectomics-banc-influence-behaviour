# P5 outcome sources: behaviour evoked by activating descending neurons

Compiled 18 October 2026 from web research only. No connectome influence values were opened or computed. No BANC metadata or BANC supplementary data were read. I also left out the DN–DN connectivity counts that Braun et al. quote, because they are connectome-derived. The only downloads were small: Dataverse JSON listings, three summary tables of 22–38 KB, Braun's Supplementary Information PDF (0.7 MB) and xlsx (90 KB), journal full-text XML from Europe PMC, two halves of Cande Figure 6 (about 0.3 MB each) and one 64 KB byte range.

Evidence labels:
- **[primary]**: I read the paper's own text, figure or supplementary table.
- **[primary-summary]**: I read the full text through a summarising fetch, not line by line.
- **[abstract]**: from the published abstract only.
- **[snippet]**: from search snippets, a database entry or another paper's citation.

---

## 1. Braun, Hurtak, Wang-Chen & Ramdya 2024, *Nature* 630:686–694 (doi 10.1038/s41586-024-07523-9; PMC11186778)

### 1a. Harvard Dataverse collection `dn_networks`: files and sizes

All five datasets are at version 1. Four were released on 11 September 2023 and HNGVGA on 16 April 2024. Sizes below come from the Dataverse API.

| Dataset | Title | Files | Total | Contents |
|---|---|---|---|---|
| 6IL0X3 | Optogenetics_headless_behavior | 52 | 9.96 GB | 50 per-fly `*_novideo.tar.gz` files (64–328 MB each) plus 2 summary tables |
| INYAYV | Optogenetics_Dfd_population_imaging | 62 | 12.42 GB | per-recording tarballs (149–300 MB), per-fly `*_processed.tar.gz` (about 1.1 MB, ROI masks and centres only), 1 summary table |
| TZK8FA | Supplementary_data | 3 | 0.77 GB | `220816_MDN3xCsChrimson_Fly5_novideo.tar.gz` (350.9 MB), `230125_BPNxCsChrimson_Fly1_novideo.tar.gz` (313.2 MB), `sleap_model.tar.gz` (101.1 MB, the SLEAP pose model) |
| K0WMM4 | Confocal_images | 21 | 1.87 GB | tif/png confocal stacks |
| HNGVGA | walking_resting_prior_stimulation | 1 | 8.6 MB | `Resting_walking_prior_stimulation.pdf`, per-fly plots split by pre-stimulus walking or resting. Not downloaded because it is over 5 MB. |

Per-genotype totals in 6IL0X3:

| Genotype | Fly tarballs | Size |
|---|---|---|
| DNa01 | 6 | 1,271 MB |
| DNa02 | 9 | 2,046 MB |
| DNb02 | 7 | 1,424 MB |
| DNg14 | 11 | 2,865 MB |
| aDN1 | 10 | 1,011 MB |
| mute | 6 | 1,153 MB |
| Dfd-background PR control | 1 | 192 MB |

**Where the processed behaviour data are.** The dataset description says each per-fly tar.gz contains trial folders with `2p/`, `behData/` and `processed/`. The `processed/` folder holds a pickled pandas dataframe (`beh_df.pkl`) with "all processed behavioral variables required to reproduce the figures". The imaging dataset also has `twop_df.pkl`. Raw videos are available only on request (about 1 TB). This means the per-trial behaviour classes and kinematics exist only inside the large tarballs. A gzip tarball cannot be read in part, so getting at the pickles means downloading the whole tarball.

**The summary tables hold metadata only, not behaviour.** I read their variable lists through the Dataverse DDI metadata and tabulated the small files.

- `headless_summary_df.tab` (24,268 B; original CSV 22,348 B; md5 0c2113d23cc1c270174b313611dad50e): 80 rows covering 20 flies × intact/headless × trials, for DfdxGCaMP6s × {MDN3, DNp09, aDN2, PR} > CsChrimson. Columns: fly_dir, trial_dir, date, genotype, fly_number, fly_id, trial_number, trial_name, GCaMP, tdTomato, CsChrimson, CsChrimson_expression_system, walkon, head, laser_stim, laser_power, stim_location, n_trials, plot_appendix, age_d, behaviour_quality, legs_intact_post, stim_response_quality_pre, exclude, comment.
- `predictions_summary_df.tab` (37,814 B; md5 2a7250b762ced10c9dce4b1df28aae06): 122 trial rows for 49 flies. Genotypes: DNa01 26, DNa02 20, DNb02 17, aDN1 21, DNg14 27, mute 11. It has the same columns plus experimenter and frames_0 to frames_6. All rows use GAL4 expression, laser on and stimulation at T1. walkon is "ball" (71) or "no" (51), the latter being headless and hanging. head is coded 1/0/TRUE/FALSE.
- `imaging_summary_df.tab` (22,009 B): 64 imaging recordings (MDN3, DNp09, aDN2, PR).

**Data that are not on Dataverse (version 1).**
- All 49 flies in `predictions_summary_df` have tarballs on Dataverse.
- Only 1 of the 20 flies in `headless_summary_df` has a tarball there, a PR control (`230426_..._PRxCsChrimson_Fly10`). The Figure 4 headless DNp09, aDN2 and MDN flies are not deposited.
- DNp42, oviDN, DNg11 and their Canton-S controls were studied later. They are absent from Dataverse, although the code refers to them (`fig_predictions.py`).

**Code.** github.com/NeLy-EPFL/dn_networks, folders `dn_experiments/` and `dn_connectomics/`.
- The behaviour labels are in `behaviour.py`: `beh_mapping = ["background","walk","rest","back","groom","leg rub","posterior"]` and a collapsed set `["background","walk","rest","back","anterior","posterior"]`.
- `params.beh_class_method = "sleap"`, so classes come from SLEAP keypoints. A motion-energy alternative is in the code.
- `fig_predictions.py` lists the per-line kinematic variables: v_turn, v_forw, frtita_neck_dist, mef_tita, ang_frtibia, anus_y_rel_neck, ovum_x_rel_neck, ovum_y and ang_frtibia_neck. [primary]

**Classifier (Methods and Supplementary Table 4) [primary].** An interpretable threshold classifier on absolute velocity, forward velocity, front-leg height and front/mid/hind-leg motion energy (ME):

| Class | Rule |
|---|---|
| Rest | v_abs ≤ 0.75 mm/s and all ME ≤ 0.75 |
| Forward walk | v_forw > 1 mm/s |
| Backward walk | v_forw ≤ −1 mm/s |
| Anterior grooming 1 | v_abs ≤ 0.75, front-leg height ≤ 0, mid and hind ME ≤ 0.75 |
| Anterior grooming 2 | v_abs ≤ 0.75, front-leg height > 0, front ME > 0.75, mid and hind ME ≤ 0.75 |
| Posterior grooming | v_abs ≤ 0.75, front ME ≤ 0.75, hind ME > 0.75 |

Anything else is "undefined". For the nine additional lines, the outcome is a line-specific continuous kinematic measure over the first 2.5 s of stimulation, not a class probability. The test is a two-sided Mann–Whitney U on per-fly means, comparing intact with headless and headless experimental with headless control.

### 1b. Lines, genotypes and controls (Supplementary Table 2) [primary]

| DN | Split | AD | DBD | Source |
|---|---|---|---|---|
| MDN ("MDN3") | SS03131 | VT023490-p65.AD | VT44845.GAL4DBD | Janelia; Bidaye 2014 |
| aDN2 | n.a. ("aDN2-spGAL4-2") | R76F12-AD | R18C11-DBD | J. Simpson; Hampel 2015 |
| DNp09 | SS01540 | VT023490-p65.AD | R38F04-GAL4.DBD | BDSC 75903 |
| DNa01 | SS00731 | R22C05-p65.AD | R56G08GAL4.DBD | BDSC 75862 |
| DNa02 | SS00730 | 75C10-p65ADZp | 87D07-ZpGdbd | Janelia |
| aDN1 | n.a. | 18C11-p65AD | R71D01-DBD | J. Simpson |
| DNb02 | SS01600 | R59B10-p65.AD | R21F05GAL4.DBD | BDSC 75901 |
| Mute | SS42606 | 26C03-p65ADZp | 84D10-ZpGDBD | Janelia; Sterne 2021 |
| DNg14 | SS04158 | R53D12-p65.AD | VT018689GAL4.DBD | BDSC 75812 |
| DNg11 | SS01550 | VT037583-p65.AD | VT025598GAL4.DBD | BDSC 75949 |
| oviDN | SS46540 | VT050660-p65.AD | VT028160-GAL4.DBD | BDSC 86832; Wang 2020 |
| DNp42 | SS57807 | R32A04-p65.AD | VT033636-GAL4.DBD | BDSC 87282; Huoviala 2020 |
| *Tested, then excluded from analysis:* Web SS41434, DNp24 SS01046, DNg30 SS02378, DNb01 SS02383, DNg16 SS01543 | | | | |

**Opsin.**
- Figures 2 and 4 used stable lines carrying 20xUAS-CsChrimson.mVenus (attP40) with Dfd-LexA > LexAop-opGCaMP6s.
- Figure 5 and Extended Data Figures 5, 6 and 10 used spGAL4 crossed to 20xUAS-CsChrimson.mVenus (attP40), BDSC 55135.
- Stimulation was a laser on the neck connective (T1/cervical), at 21 µW as standard.

**Controls.** No-GAL4 controls: wild-type Phinney Ridge ("PR", Dickinson lab) × UAS-CsChrimson. The later-studied DNp42, oviDN and DNg11 used Canton-S × UAS-CsChrimson instead. Each fly gave 10 intact trials, then 10 headless trials on the ball, then 10 headless trials hanging. Control n was mostly 5 flies.

**"Mute".** An SEZ descending interneuron named "Mute" by Sterne et al. 2021 (eLife 10:e71679, SEZ split-GAL4 collection; "Mute axonal projections in the pattern of SS47305"). Its FlyBase/VFB term is FBbt_00051917, "adult mute subesophageal neuron", with synonym **DNge172** (a FlyWire hemilineage name). Braun could not find Mute (or aDN1, aDN2, Web or DNp42) in MANC. "Web" is FBbt_00051961, **DNg74**.

**Line selection (possible bias).** The nine additional lines were chosen for very high or very low DN–DN connectivity in FAFB. Lines also had to have a clean split and VNC projections outside the wing neuropil, because wings were removed in this assay. Of 14 tested lines, Braun analysed only those with a known intact phenotype (DNp42, aDN1, DNa01, DNa02, oviDN, DNg11) or a clear headless phenotype (DNb02, DNg14, Mute). Web, DNp24, DNg30, DNb01 and DNg16 were excluded for having no obvious phenotype on the ball. These five are usable "no clear phenotype" outcomes for this assay.

**DNp09 dose caveat.** Heterozygous flies mostly walked forward. Homozygous DNp09 > CsChrimson flies mostly froze.

### 1c. Behaviour evoked in intact and headless flies [primary]

| DN | Intact | Headless | Statistic | Suggested P5 class |
|---|---|---|---|---|
| DNp09 | forward walking | no forward walking (p = 0.006); stereotyped abdominal contraction (p = 0.006 vs headless control) | Fig. 4b,f | forward walking (intact) |
| aDN2 | antennal grooming (at 41.6 µW; rest at 21 µW) | no grooming (p = 0.006); front-leg approach towards the head (p = 0.030) | Fig. 4c,g; ED Fig. 1d | anterior grooming |
| MDN | backward walking | backward walking retained (p = 0.265 intact vs headless) | Fig. 4d | backward walking |
| Control (PR) | no reliable behaviour (arousal) | — | Fig. 4e | — |
| DNp42 | backing up (citing Huoviala 2020) | lost (forward velocity) | ED Fig. 5a | backward walking |
| aDN1 | grooming | uncoordinated, slower front-leg movements; front-leg approach similar | ED Fig. 5b | anterior grooming |
| DNa01 | in-place turning (turn and side velocity) | lost | ED Fig. 5c | turning |
| DNb02 | weak turning | turning lost (p = 0.001); front-leg flexion at onset, seen as a forward-velocity spike | Fig. 5f; ED Fig. 5d | turning (weak) |
| DNa02 | weak turning | lost | ED Fig. 5e | turning (weak) |
| oviDN | downward abdominal curling (ovum vertical position) | retained (p = 0.040 vs control) | ED Fig. 6a | egg-laying/abdomen |
| DNg11 | foreleg rubbing (tibia–tarsus angle) | retained (p = 0.014 vs control) | ED Fig. 6b | front-leg rubbing |
| Mute | ovipositor extension | retained (headless vs control p = 0.117, n.s.) | ED Fig. 6c | egg-laying/abdomen |
| DNg14 | abdominal dip and vibration | retained (p = 0.003 vs control) | Fig. 5g; ED Fig. 6d | abdomen |
| GF (DNp01) | not tested; cited as take-off in intact and headless flies | — | Methods | take-off/escape |
| BPN (brain neuron, not a DN) | forward walking | — | Suppl. Fig. 1 | — |

Exact p-values are in Supplementary Table 5. Supplementary Table 8 is an xlsx with six sheets. I read only Sheet 4 (name equivalences to FAFB root IDs) and Sheet 5 (literature phenotype aggregation). I did not read Sheets 1–3 and 6, which hold connectome-derived DN clusters and connectivity statistics. **Sheet 5 is a ready-made literature table of 35 DN phenotypes with citations.** It is summarised in §3.

---

## 2. Cande et al. 2018, *eLife* 7:e34275 (PMC6031430)

**Design [primary].**
- 130 of the sparsest Namiki split lines (about 160 neurons, 58 anatomical types) crossed to 20xUAS-CsChrimson-mVenus in attP18.
- Male flies, freely behaving in 3 cm arenas. Six retinal-fed experimental and six non-retinal-fed control flies of the **same genotype** per line. There was no empty-split or no-GAL4 control.
- Red light 15 s on / 45 s off at 5 mW/cm². 49 weak or no-phenotype lines were re-run at 9 mW/cm² with 0.4 mM retinal.
- Analysis uses Berman-style unsupervised behaviour maps (PCA, wavelets, t-SNE, watershed regions).
- A map region counts as significant if both of these hold:
  - its density during the first 3 s of light rises above the inter-stimulus baseline;
  - that rise is larger in experimental than in control flies (Wilcoxon rank-sum with Šidák correction, p < 0.05).
- Totals:
  - 91 of 130 lines were significant at low light; 119 of 130 (90%) after pooling.
  - 86 lines had a single significant region.
  - Phenotypes were estimated for 47 of 58 DN types.

**Behaviour-space regions (human-curated, Fig. 1C) [primary].**
- Top: anterior movements (eye/antennal grooming, proboscis extension).
- Upper left: anterior-directed foreleg movements.
- Upper right: slow or still.
- Centre: wing and abdomen movements (body/abdomen grooming, abdomen bending, wing extension).
- Bottom: locomotion, slow (left) to fast (right).

**Per-line outcome data and where they are.**
- **Figure 2—source data 1** ("Analysis of all the descending neuron split-GAL4 lines") is `elife-34275-fig2-data1-v2.zip`, 45.9 MB. Reading its zip central directory with a 64 KB range request showed it holds **one PDF**, `Stern_11-12-2017-RA-eLife-34275R1_Supplementary_File_1.pdf` (50.0 MB uncompressed). It is presumably per-line map plots, but I have not seen it. It is not a machine-readable table, and it was not downloaded because it is over the limit.
- **Dryad doi:10.5061/dryad.fr89c0c** holds a single file, `opto_movies.zip` (2.21 GB): 1 s before and after each stimulation for all flies and trials. There are no tables. The Dryad API now needs authentication to download.
- No GitHub repository or per-line table was found.
- **Figure 6B is the per-DN-type outcome figure.** For each DN type it shows the averaged significant-density map (colour = density, ×10⁻⁶; N = number of lines averaged), grouped by phenotype class. It gives no p-values, only maps.
- Figure 3 shows per-line entropy time courses. Figure 4 shows lines with multiple regions:
  - SS01540 (DNp09): run, then pause or freeze.
  - SS02542 (DNb01).
  - SS01049 (DNp10): anterior reaching plus wing flicking.
- Figure 2 shows SS02635 (DNg07 + DNg08): head grooming.
- Figure 2 also shows SS01602 (DNg25): transient fast running.

**Figure 6B grouping (my visual transcription; Namiki short names, e.g. A1 = DNa01, G11 = DNg11, P9 = DNp09) [primary, from image].**

| Class (Cande) | DN types (N lines averaged, where shown) |
|---|---|
| Fast locomotion | A4+A10; A5; A7 (4); A8; B5; B6; C2; G7 (5); G9; G16; G25; G27; P1 (3); P2+P11 (2); P5; P7+P13; P16; P17; P18 |
| Anterior movements (reaching) | G1 (4); G10 (3); G13 (2); G17 (2); G26 (4); P3 (5); P6 (2); P7 (2); P15; P20 (3) |
| Slow locomotion | A5+A7 (2); B2 (3); D2+D3 (3); G3 (4); G15 |
| Slow/still | B1 (2); D2 (2); P2 (2); P9 |
| Broad locomotion | A1; A2; B3 (2); P4 (4); P26; P28 (3) |
| Anterior groom | G7+G8; G12 (2) |
| Wing & abdomen movements | G2 (7); G11 (5); G30 (6); P10 (4); P27 (2); P29; pIP10 |

The text says DNa01, DNa02 and DNp26 produce a global rise in locomotion, DNp29 drives abdomen grooming, and DNg10 and DNg13 drive different anterior reaching movements. Several panels are faint (A7, G7, G27, G15, D2, P27), so their assignment is weak.

**Conflicts with later work.**
- Cande places G11 (DNg11) under wing/abdomen, whereas Braun and Guo report foreleg rubbing.
- Cande places P9 (DNp09) under slow/still, consistent with the freezing in Zacarias 2018. Braun saw forward walking in heterozygotes.

**Mapping lines to types.** Namiki et al. 2018 (eLife 7:e34272) defines the lines. Zung et al. 2025 (bioRxiv 10.1101/2025.02.22.639679) compiles 806 split lines covering 190 DN types. That catalogue has no behavioural data.

---

## 3. Other published DN activation results

Method key:
- CsCh = CsChrimson
- TrpA1 = thermogenetic
- intact-free = freely behaving
- tethered = on a ball or in flight

| DN type | Other names | Method | Prep | Evoked behaviour | Citation | Seen as |
|---|---|---|---|---|---|---|
| MDN | DNp50; DNxn049/050; FlyWire DNpe078; BANC "MDN" | thermogenetic screen | intact-free | backward walking ("sufficient to trigger backward walking") | Bidaye et al. 2014, Science 344:97 | [abstract]; TrpA1 from press-release [snippet] |
| MDN | — | CsCh | tethered **decapitated** | steady backward walking (25 s stimulus) | Feng et al. 2020, Nat Commun (PMC7710706) | [primary] |
| MDN (unilateral) | — | unilateral activation | intact | backward walking with turning | Sen et al. 2017, Curr Biol 27:766 | [abstract] |
| DNp09 (P9) | DNxl017 | CsCh | intact-free | forward walking with ipsilateral turning; unilateral → ipsilateral forward turns | Bidaye et al. 2020, Neuron 108:469 (bioRxiv 798439) | [primary-summary] |
| DNp09 | — | CsCh (retinal vs no-retinal) | intact-free arena | freezing, more likely at low walking speed | Zacarias et al. 2018, Nat Commun 9:3697 | [primary] |
| aDN1, aDN2 | aDN1 = DNg62 / DNfl008 / FlyWire DNge197; aDN2 = DNge078 | dTrpA1 (several spGAL4 pairs) | intact, ± antennae | antennal grooming | Hampel et al. 2015, eLife 4:e08758 | [primary] |
| DNa02 (unilateral) | DNxl002 | CsCh, SPARC mosaic, 200 ms | tethered on ball | ipsiversive turning (shorter inside-turn strides); bilateral → slower forward walking | Yang et al. 2024, Cell 187:6290 | [primary] |
| DNa02 (unilateral) | — | ReaChR | tethered on ball | weak ipsiversive rotation; GtACR1 inhibition of DNa01 reduced sideways speed | Rayshubskiy et al. 2025, eLife 102230 | [primary] |
| DNg13 | DNxl005 | depolarising current (CsCh line also hit an AN that stopped walking) | tethered | ipsilateral turning; longer contralateral strides | Yang et al. 2024 | [primary] |
| DNg11 | DNxn014 | CsCh | intact | front-leg rubbing; unilateral activation gives bilateral rubbing | Guo, Zhang & Simpson 2022, Curr Biol 32:823 | [abstract]/[snippet] |
| DNg12 | DNfl001–003 | CsCh | intact | ventral head sweeps plus leg rubbing (VFB: ipsilateral ventral head and front-leg grooming) | Guo et al. 2022 | [snippet] |
| oviDN (oviDN-SS1/SS2) | oviDNa, oviDNb, oviDNb′ (= DNpe038/SLP410); six female types in Stürner 2025 | CsCh, 5 s | intact-free females | abdomen bending and ovipositor extrusion (virgin and mated); egg deposition (mated only) | Wang et al. 2020, Nature 579:101 | [primary-summary] |
| GF | DNp01 = DNlt002 | P2X2 ("giant fiber system") | intact (headless according to Braun's citation) | jumping, wing beating, flight | Lima & Miesenböck 2005, Cell 121:141 | [abstract] |
| GF | — | CsCh | intact-free (FlyPEZ) | take-off > 90%, mostly short-mode; no postural adjustment | Dombrovski et al. 2023, Nature 613:534 (PMC9849133); also von Reyn et al. 2014 | [primary-summary]; von Reyn [abstract] |
| DNp11 | DNxn029 | CsCh | intact-free | forward leaning; forward take-offs | Dombrovski 2023 | [primary-summary] |
| DNp02 (and +DNp04) | DNp02 = DNlt003 | CsCh | intact-free | backward leaning; with DNp04, backward take-offs | Dombrovski 2023 | [primary-summary] |
| DNp04 | DNlt004 | CsCh | intact-free | omnidirectional long-mode take-off (low rate) | Dombrovski 2023 | [primary-summary] |
| DNp07, DNp10 | DNp07 = DNxn027; DNp10 = DNxl018 | CsCh | tethered, flying and non-flying | landing-like extension of all six legs (24/24 trials) | Ache et al. 2019, Nat Neurosci (PMC7444277) | [primary] |
| DNg02 (population, about 15 pairs) | DNut007–010 | CsCh, about 14 lines | tethered flight | wingbeat amplitude rises with the number of cells targeted | Namiki et al. 2022, Curr Biol 32:1189 (PMC9206711) | [abstract]+[primary-summary] |
| DNg07 (SS01074) | — | CsCh | tethered flight | decreased wingbeat amplitude; DNg29 (SS01075) no change; empty split SS03500 no change | Namiki 2022, Fig. 1D; screen of 50 lines / 29 DNs in Table S1 (not read) | [primary-summary] |
| DNae014 | "AX"; hemibrain PS017 | CsCh (2-photon focal or SPARC) | tethered flight | ipsilateral flight saccade | Ros, Omoto & Dickinson 2024, Curr Biol 34:531 | [primary-summary] |
| DNb01 | DNxn005 | CsCh (SPARC) | tethered flight | smaller, slower syndirectional saccades; no phenotype on ball (Braun) | Ros 2024 | [primary-summary] |
| pIP10 | fru-pIP10 | thermogenetic | intact males | courtship song (wing vibration) | von Philipsborn et al. 2011, Neuron 69:509 | [abstract] |
| aSP22 | DNa12 | activation (method not verified) | intact males | proboscis extension → abdomen bending → foreleg lifting, with simultaneous leg movement before the sequence | McKellar et al. 2019, Curr Biol 29:426 | [abstract]+[snippet] (VFB) |
| DNg07+DNg08 (SS02635) | DNg08 = DNut015 | CsCh | intact-free | head grooming | Cande 2018, Fig. 2 | [primary] |
| DNg25 (SS01602) | — | CsCh | intact-free | transient fast running | Cande 2018 | [primary] |
| DNp42 | DNxn076; FlyWire DNpe070 | (not read) | intact | backing up in response to aversive odour | Huoviala et al. 2020, bioRxiv 394403 (via Braun) | [snippet] |

Braun's Supplementary Table 8 Sheet 5 adds further literature phenotypes, all **[snippet]**. Some are connectome-inferred, not activation results:
- DNp20/DNOVS1: optomotor rotation response in flight (Suver 2016; physiology).
- DNg13 and DNa02: stride modulation (Yang 2023).
- DNb02: putative turning (Aimon 2023; imaging).
- DNp04, DNp11, DNp02: directional long-mode take-off.
- Inferred from MANC connectivity in Cheong 2023, so **not activation and not to be used**: DNp05, DNp06 and DNp35 (putative long-mode take-off); DNp03 (looming/turning in flight); DNa05 and DNa04 (putative flight steering); DNa08 (flight power); DNp31 (power); DNa10 (steering/power).
- DNg10: anterior reaching (Cande).
- DNb05, DNg28: sensory or modulatory.

**Halting.** Sapkal et al. 2024 (Nature 634:191) identify Foxglove and Bluebell as SEZ *local* neurons with a short stochastic descending branch, and Brake as a VNC neuron. They are not classical DNs, so they are left out.

**2024–2026 screens.** I found no new multi-DN behavioural activation screen. Zung et al. 2025 is a driver-line catalogue only. No BANC companion activation screen turned up.

---

## 4. Name mapping (published names → FlyWire/MANC/Stürner names)

Synonyms are from FlyBase/VFB ontology terms, queried through the VFB Solr API, and from Braun Supplementary Table 8 Sheet 4. "DNxx###" names with a neuropil code (DNxl, DNut, DNfl, DNhl, DNxn, DNlt, DNnt, DNwt) are MANC types. Names with ge/pe/ae (DNge078, DNpe078, DNae003) are FlyWire hemilineage-based consensus names. VFB lists "MDN" as a synonym used by Bates et al. 2025 (BANC), so BANC appears to use "MDN".

| Published name | Equivalents | Source |
|---|---|---|
| MDN (moonwalker) | DNp50 (Stürner 2025; Schlegel 2024); DNxn049, DNxn050 (narrow, Stürner); FlyWire consensus DNpe078 (4 root IDs) | VFB FBbt_00111308; Braun Methods |
| aDN1 | DNg62; DNfl008 (MANC); FlyWire consensus DNge197 (2 root IDs) | VFB FBbt_00111647; Braun Methods |
| aDN2 | DNge078 (2 root IDs) | VFB FBbt_00111648; Braun Methods |
| oviDN | oviDNa, oviDNb, oviDNb′ (= oviDNa_b = DNpe038 = SLP410); Stürner defines six female types (incl. oviDNx; unmatched oviDNd, oviDNv) and male pMP1 | VFB; Braun Sheet 4; Stürner 2025 |
| Mute | DNge172 ("adult mute subesophageal neuron") | VFB FBbt_00051917 |
| Web | DNg74 | VFB FBbt_00051961 |
| Giant fibre | DNp01 = DNlt002 | VFB FBbt_00004020 |
| P9 | DNp09 = DNxl017 | VFB FBbt_00047642 |
| DNa01 | DNxl001; FlyWire DNae003 | VFB; Braun |
| DNa02 | DNxl002 | VFB |
| DNg13 | DNxl005 | VFB |
| DNb02 | DNut004 | VFB |
| DNg14 | DNhl001 | VFB |
| DNg11 | DNxn014 | VFB |
| DNg12 | DNfl001, DNfl002, DNfl003 (population) | VFB |
| DNp42 | DNxn076; FlyWire DNpe070 | VFB; Braun |
| DNp07 | DNxn027 | VFB |
| DNp10 | DNxl018 | VFB |
| DNp02 / DNp04 / DNp11 | DNlt003 / DNlt004 / DNxn029 | VFB |
| DNp15 (DNHS1) | DNut022 | VFB |
| DNp20 (DNOVS1) | DNxn035 | VFB |
| DNg02 | DNut007–DNut010 | VFB |
| DNg08 | DNut015 | VFB |
| DNg10 | DNnt002 | VFB |
| DNb01 | DNxn005 | VFB |
| DNa08 | DNwt001 | VFB |
| aSP22 | DNa12 | VFB |
| DNp29 (NPF P1) | DNxn043 | VFB |
| DNae014 | "AX"; hemibrain PS017 | Ros 2024 |

Check each against BANC's own cell_type naming before matching. I did not open BANC metadata.

---

## 5. Tadres et al. 2025 caveat (*Genetics*, doi 10.1093/genetics/iyaf174; PMC12606430)

Tadres, Shiozaki, Tastekin, Stern and Louis, "An essential experimental control for functional connectivity mapping with optogenetics". David Stern is also an author of Cande 2018.

**Finding.**
- Low-level, GAL4-independent ("leaky") Chrimson expression causes strong artefactual GCaMP responses in presumed postsynaptic neurons, even when no GAL4 is present.
- Withholding all-trans retinal removes the signal but "does not provide an experimental control for leaky Chrimson expression".
- Leakiness "appears to be an inherent feature of current Chrimson transgenes" [abstract].

**Constructs [primary-summary].**
- False positives in functional imaging with:
  - 20xUAS-CsChrimson::tdTomato in su(Hw)attP1;
  - 20xUAS-IVS-CsChrimson::tdTomato at JK73A;
  - 5xUAS-CsChrimson-mCherry in su(Hw)attP5.
- Immunostaining showed leaky expression for insertions in **attP18, attP40 and attP2**, with "weak Chrimson expression ... throughout the brain for all landing sites tested" and site-specific patterns. The protocerebral bridge was leaky at every site.
- The examples were larval descending pathways (PDM-DN → SEZ-DN1) and adult mushroom-body γ-lobe recordings.

**Scope.** The paper tests functional-connectivity imaging only. No behavioural experiments or screens are tested or discussed, beyond citing earlier UAS-alone behavioural effects for TNT and TrpA1-RNAi.

**Recommendations.**
- Run a matched Gal4-negative, retinal-positive control under identical conditions.
- Choose light intensity and duration so that only Gal4+ flies respond. Their example was 8 µW/mm² for 1 s.

**What this means for P5 outcomes.**
- Braun 2024 used attP40 CsChrimson **with no-GAL4 controls** (PR or Canton-S × UAS-CsChrimson). Its contrasts therefore already account for leak.
- Cande 2018 used attP18 CsChrimson with **no-retinal, same-genotype controls only**. In principle, a leak-driven light response common to all lines could be counted as a line phenotype. Two things suggest this is minor in practice: it would show as a shared effect across lines, and Namiki 2022 found no wing-amplitude response with the empty split SS03500. Still, the Cande outcomes should carry this caveat.
- Most other activation studies above used no-retinal or parental controls. Only Feng 2020, Rayshubskiy 2025 and Namiki 2022 name an empty split-GAL4 control.

---

## 6. Not verified, or gaps

- **Cande per-line data.** I did not open the 50 MB source-data PDF or the 2.2 GB movies. Figure 6B was transcribed by eye, and faint panels are uncertain. Per-line significant regions and line-to-type assignments beyond Figure 6 are unchecked.
- **Braun.**
  - I did not open the HNGVGA PDF (8.6 MB) or any per-fly tarball.
  - The Figure 4 headless data for DNp09, aDN2 and MDN and the DNp42, oviDN and DNg11 data seem not to be public. A later Dataverse or Zenodo deposit is possible but was not found.
  - Exact Supplementary Table 5 p-values were transcribed from the PDF text layer.
- **Bidaye 2014.** The activation method (TrpA1) and whether decapitated flies were tested are not confirmed from the paper itself.
- **von Reyn 2014.** GF CsChrimson take-off is confirmed only through Dombrovski 2023 and the abstract.
- **Lima & Miesenböck 2005.** "Headless" rests on Braun's citation; the abstract does not say it.
- **Guo et al. 2022.** I could not reach the full text (the NSF-PAR copy refused the connection). The DNg11/DNg12 methods, whether decapitated flies were tested, and any further DNs in that paper are unverified.
- **McKellar 2019.** Activation method not verified. Huoviala 2020 (DNp42) not read.
- **Feng et al. 2024** (bioRxiv 10.1101/2024.06.27.601106, "A central steering circuit"). Its unilateral DNa02 activation result is cited by Rayshubskiy 2025 but I did not read it.
- **Namiki 2022 Table S1** (50 lines / 29 DNs, wingbeat-amplitude screen) not read. It is a candidate source of wing-DN outcomes, including nulls.
- **Missing classes.** I found no activation studies for neck, head-movement, haltere or proboscis-specific DNs within budget. Candidates to search: DNp15/DNHS1 and other neck DNs; proboscis DNs in Sterne 2021 and the McKellar line; Lee & Doe 2021 (MDN, adult and larva).
- **BANC names.** BANC cell_type names for each type above were not checked.
- **Tadres attP18/attP40/attP2 results** were read through a summarising fetch, not verbatim.
