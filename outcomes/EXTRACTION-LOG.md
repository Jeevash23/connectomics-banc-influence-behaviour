# P5 blind outcome extraction: log

This log belongs to the sealed outcome table for P5 (`lines.csv`, `dn_outcomes.csv`). The extraction followed `EXTRACTION.md` and was carried out on 18 October 2026 by a separate assistant session started by the coordinating assistant. No BANC influence file, wiring-based prediction or earlier transcription was seen; section H gives the details. The tables were built by a script from the records listed here, and the class rules of `EXTRACTION.md` section 5 were applied by that script.

Two further assistant sessions (readers A and B), started from this session with the same blinding rules, read the listed single-type studies: reader A read sources 1–13 of the single-type list, reader B sources 14–24 (Ache2019 to Cao2026). Their search queries and fetched addresses are reproduced in section D. Every record they returned was checked and mapped to the frozen vocabulary by the extractor. Several of their abstract-only sources were then read in full by the extractor (section B).

The records and the script that built both tables are kept in `outcomes/build/` (`records_mine.py`, `records_agents.py`, `matching.py`, `build.py`, `seal.py`, `count_red.py`); their digests are listed in `SEALED.json`. Re-running `build.py` reproduces `lines.csv` and `dn_outcomes.csv` exactly.

## A. Files opened in the project

- `outcomes/EXTRACTION.md` and `outcomes/banc_dn_types.csv` (cell-type names, neuron counts and cross-dataset names only). Nothing else under `08-Connectomics/` was opened.
- The shared notes folder holds a note named `P5-protocol-frozen.md`. It was not opened, because it may summarise wiring-derived pilot material. The P1 and P6 notes there were not opened either; they concern other projects.

## B. Sources and how each was read

Records per source are in `lines.csv`. "Full text" includes preprints where the journal version could not be reached.

| Tag | Citation | Route | Access |
| --- | --- | --- | --- |
| Braun2024 | Braun J, Hurtak F, Wang-Chen S, Ramdya P. Descending networks transform command signals into population motor control. Nature 630:686–694 (2024). doi:10.1038/s41586-024-07523-9 | Europe PMC full-text XML (PMC11186778); Supplementary Information PDF (MOESM1, 0.7 MB). Used: Figs 2, 4 and 5; Extended Data Figs 1, 5 and 6; Methods; Supplementary Tables 2, 4 and 5. Supplementary Table 8 was not downloaded or opened. | full text |
| Cande2018 | Cande J, Namiki S, Qiu J, Korff W, Card GM, Shaevitz JW, Stern DL, Berman GJ. Optogenetic dissection of descending behavioral control in Drosophila. eLife 7:e34275 (2018). doi:10.7554/eLife.34275 | Europe PMC full-text XML (PMC6031430); Figure 6 image (eLife IIIF, 0.4 MB). Used: text, Fig. 2, Fig. 4 and Fig. 6B. | full text |
| Namiki2022 | Namiki S, Ros IG, Morrow C, Rowell WJ, Card GM, Korff W, Dickinson MH. A population of descending neurons that regulates the flight motor of Drosophila. Curr Biol 32:1189–1196.e6 (2022). doi:10.1016/j.cub.2022.01.008 | Author manuscript XML via the PMC OAI service (PMC9206711); Figure 1 image (PMC CDN, 0.9 MB); Supplemental Information (CaltechAUTHORS, 8.2 MB). Used: text, Fig. 1D,E, Fig. 3, Table S1. | full text |
| Bidaye2014 | Bidaye SS, Machacek C, Wu Y, Dickson BJ. Neuronal control of Drosophila walking direction. Science 344:97–101 (2014). doi:10.1126/science.1249964 | Abstract (Europe PMC; FlyBase FBrf0224613). Full text paywalled, confirmed in the built-in browser. | abstract only |
| Feng2020 | Feng K, Sen R, Minegishi R, Dübbert M, Bockemühl T, Büschges A, Dickson BJ. Distributed control of motor circuits for backward walking in Drosophila. Nat Commun 11:6166 (2020). doi:10.1038/s41467-020-19936-x | PMC7710706; bioRxiv 10.1101/2020.07.11.198663 v1 (reader A). Supplementary Table 1 (in a 44.7 MB PDF) not fetched. Published in Nat Commun, not eLife as the brief said. | full text |
| Sen2017 | Sen R, Wu M, Branson K, Robie A, Rubin GM, Dickson BJ. Moonwalker descending neurons mediate visually evoked retreat in Drosophila. Curr Biol 27:766–771 (2017). doi:10.1016/j.cub.2017.02.008 | Reader A reached only the abstract; the extractor read the full text in the built-in browser (cell.com open archive). Supplemental Experimental Procedures not read. | full text |
| Bidaye2020 | Bidaye SS, Laturney M, Chang AK, Liu Y, Bockemühl T, Büschges A, Scott K. Two brain pathways initiate distinct forward walking programs in Drosophila. Neuron 108:469–485.e8 (2020). doi:10.1016/j.neuron.2020.07.032 | PMC9435592 (reader A). | full text |
| Zacarias2018 | Zacarias R, Namiki S, Card GM, Vasconcelos ML, Moita MA. Speed dependent descending control of freezing behavior in Drosophila melanogaster. Nat Commun 9:3697 (2018). doi:10.1038/s41467-018-05875-1 | PMC6135764 (reader A). | full text |
| Hampel2015 | Hampel S, Franconville R, Simpson JH, Seeds AM. A neural command circuit for grooming movement control. eLife 4:e08758 (2015). doi:10.7554/eLife.08758 | Europe PMC full-text XML (PMC4599031) (reader A). | full text |
| Yang2024 | Yang HH, Brezovec BE, Serratosa Capdevila L, Vanderbeck QX, Adachi A, Mann RS, Wilson RI. Fine-grained descending control of steering in walking Drosophila. Cell 187:6290–6308.e27 (2024). doi:10.1016/j.cell.2024.08.033 | Europe PMC full-text XML (PMC12778575) (reader A). | full text |
| Rayshubskiy2025 | Rayshubskiy A, Holtz SL, Bates AS, Vanderbeck QX, Serratosa Capdevila L, Rockwell V, Wilson RI. Neural circuit mechanisms for steering control in walking Drosophila. eLife 13:RP102230 (2025). doi:10.7554/eLife.102230 | Europe PMC full-text XML (PMC12279373) (reader A). No DNa01 activation is reported (silencing only). | full text |
| Guo2022 | Guo L, Zhang N, Simpson JH. Descending neurons coordinate anterior grooming behavior in Drosophila. Curr Biol 32:823–833.e4 (2022). doi:10.1016/j.cub.2021.12.055 | Reader A reached only the abstract; the extractor read the full text in the built-in browser (cell.com, open access), including the genotype table. | full text |
| Wang2020 | Wang F, Wang K, Forknall N, Patrick C, Yang T, Parekh R, Bock D, Dickson BJ. Neural circuitry linking mating and egg laying in Drosophila females. Nature 579:101–105 (2020). doi:10.1038/s41586-020-2055-9 | PMC7687045 author manuscript (reader A). | full text |
| Lima2005 | Lima SQ, Miesenböck G. Remote control of behavior through genetically targeted photostimulation of neurons. Cell 121:141–152 (2005). doi:10.1016/j.cell.2005.02.004 | Reader A reached only the abstract; the extractor read the full text in the built-in browser (cell.com open archive). | full text |
| vonReyn2014 | von Reyn CR, Breads P, Peek MY, Zheng GZ, Williamson WR, Yee AL, Leonardo A, Card GM. A spike-timing mechanism for action selection. Nat Neurosci 17:962–970 (2014). doi:10.1038/nn.3741 | Reader A's web fetch of the Janelia library PDF failed to parse but saved the file (1.5 MB); the extractor read it locally with pdftotext. | full text |
| Dombrovski2023 | Dombrovski M, Peek MY, Park J-Y, Vaccari A, Sumathipala M, Morrow C, Breads P, Zhao A, Kurmangaliyev YZ, Sanfilippo P, Rehan A, Polsky J, Alghailani S, Tenshaw E, Namiki S, Zipursky SL, Card GM. Synaptic gradients transform object location to action. Nature 613:534–542 (2023). doi:10.1038/s41586-022-05562-8 | PMC9849133 (reader A). Supplementary Table 2 (line IDs) not read. | full text |
| Ache2019 | Ache JM, Namiki S, Lee A, Branson K, Card GM. State-dependent decoupling of sensory and motor circuits underlies behavioral flexibility in Drosophila. Nat Neurosci 22:1132–1139 (2019). doi:10.1038/s41593-019-0413-4 | PMC7444277 (reader B). | full text |
| Ros2024 | Ros IG, Omoto JJ, Dickinson MH. Descending control and regulation of spontaneous flight turns in Drosophila. Curr Biol 34:531–540.e5 (2024). doi:10.1016/j.cub.2023.12.047 | PMC10872223 (reader B). | full text |
| McKellar2019 | McKellar CE, Lillvis JL, Bath DE, Fitzgerald JE, Cannon JG, Simpson JH, Dickson BJ. Threshold-based ordering of sequential actions during Drosophila courtship. Curr Biol 29:426–434.e6 (2019). doi:10.1016/j.cub.2018.12.019 | Author-hosted PDF (simpson.mcdb.ucsb.edu) read as text through r.jina.ai (reader B). | full text |
| Huoviala2020 | Huoviala P, Dolan MJ, Love FM, Myers P, Frechter S, Namiki S, et al., Jefferis GSXE. Neural circuit basis of aversive odour processing in Drosophila from sensory input to descending output. bioRxiv 10.1101/394403 v2 (2020) | bioRxiv full text v2 (reader B). Fig. S5 not read. | full text |
| Croke2025 | Croke H, Jang H, Ludlow BK, Leung A, Eichler K, Stürner T, Costa M, Cohen I, Ausborn J, von Reyn CR. Drosophila DNp03 descending neurons serve as a hub within a flight saccade network. Curr Biol 36:133–150.e5 (online December 2025). doi:10.1016/j.cub.2025.11.035 | PMC12977095 author manuscript (reader B). | full text |
| Liessem2026 | Liessem S, Dahlhoff S, Iqbal FM, et al., Ache JM. Control of walking direction by descending and dopaminergic neurons in Drosophila. Curr Biol 36:3808–3822.e6 (2026). doi:10.1016/j.cub.2026.06.045 | Journal version not reachable; read as bioRxiv 10.1101/2025.07.22.666129 v1 (reader B). | full text (preprint) |
| Dallmann2026 | Dallmann CJ, Mukthar Iqbal F, Liebscher S, et al., Ache JM. A dedicated brain circuit controls forward walking in Drosophila. bioRxiv 10.64898/2026.01.04.697356 v1 (2026) | bioRxiv full text (reader B). | full text (preprint) |
| Sapkal2026 | Sapkal N, Kumar DS, Sunke S, Mancini N, Murakami K, Bidaye SS. Central versus peripheral neural control of a coordinated walking pattern in Drosophila. bioRxiv 10.64898/2026.04.29.721658 v1 (2026) | bioRxiv full text (reader B). Supplementary Tables 1–2 not read. | full text (preprint) |
| Cao2026 | Cao S, Anderson DJ. Neural control of coordinated wing and leg movements during a terrestrial threat display. bioRxiv 10.1101/2025.10.25.684556 v1 (2025); PMC12633336 | bioRxiv and PMC full text (reader B). The brief's "Cao and Anderson 2026" was matched to this preprint; no 2026 journal version was found. | full text (preprint) |
| Wang2020b | Wang F, Wang K, Forknall N, Parekh R, Dickson BJ. Circuit and behavioral mechanisms of sexual rejection by Drosophila females. Curr Biol 30:3749–3760.e3 (2020). doi:10.1016/j.cub.2020.07.083 | Further search. Full text read in the built-in browser (cell.com open archive). Tagged `Wang2020b` because `Wang2020` is the listed oviDN paper. | full text |
| Wang2021 | Wang K, Wang F, Forknall N, Yang T, Patrick C, Parekh R, Dickson BJ. Neural circuit mechanisms of sexual receptivity in Drosophila females. Nature 589:577–581 (2021). doi:10.1038/s41586-020-2972-7 | Further search. Read as bioRxiv 10.1101/2020.08.07.241919 (web fetch). | full text (preprint) |
| Steinfath2025 | Steinfath E, Khalili A, Stenger M, Schultze BL, Nair S, et al. A neural circuit for context-dependent multimodal signaling in Drosophila. Nat Commun (2025). doi:10.1038/s41467-025-64907-9 | Further search. Europe PMC full-text XML (PMC12559195). | full text |
| Shiozaki2024 | Shiozaki HM, Wang K, Lillvis JL, Xu M, Dickson BJ, Stern DL. Activity of nested neural circuits drives different courtship songs in Drosophila. Nat Neurosci (2024). doi:10.1038/s41593-024-01738-9 | Further search. Europe PMC full-text XML (PMC11452343). | full text |
| Roemschied2023 | Roemschied FA, Pacheco DA, Aragon MJ, Ireland EC, Li X, Thieringer K, Pang R, Murthy M. Flexible circuit mechanisms for context-dependent song sequencing. Nature (2023). doi:10.1038/s41586-023-06632-1 | Further search. Europe PMC full-text XML (PMC10600009). | full text |
| Gaitanidis2025 | Gaitanidis A, Pampanin V, Thiem J, Kalaras G, et al. The Drosophila escape motor circuit shows differential vulnerability to aging linked to functional decay. PLoS Biol (2025). doi:10.1371/journal.pbio.3003553 | Further search. Europe PMC full-text XML (PMC12707685). | full text |
| Li2024 | Li M, Chen DS, Junker IP, Szorenyi FI, Chen GH, et al. Ancestral neural circuits potentiate the origin of a female sexual behavior in Drosophila. Nat Commun (2024). doi:10.1038/s41467-024-53610-w | Further search. Europe PMC full-text XML (PMC11519493). | full text |
| Sapkal2024 | Sapkal N, Mancini N, Kumar DS, Spiller N, et al., Bidaye SS. Neural circuit mechanisms underlying context-specific halting in Drosophila. Nature 634 (2024). doi:10.1038/s41586-024-07854-7 | Found in further search 8 and pointed out again by reader B. Europe PMC full-text XML (PMC11446846); Figure 2 image (PMC CDN, 0.2 MB). | full text |
| Buchsbaum2025 | Buchsbaum E, Schnell B. Activity of a descending neuron associated with visually elicited flight saccades in Drosophila. Curr Biol (2025). doi:10.1016/j.cub.2024.12.001 | Named by reader B; read as bioRxiv 10.1101/2024.08.22.608914 v1 (web fetch). | full text (preprint) |
| Liessem2025 | Liessem S, Asinof SK, Nern A, Sumathipala M, et al. Parallel neuronal ensembles control behavior across sensorimotor levels in Drosophila. bioRxiv 10.64898/2025.12.13.693955 v1 (2025) | Named by reader B; bioRxiv full text read in three web fetch segments. Supplementary Table 3 (line IDs) not read. | full text (preprint) |

## C. Sources read without records, and sources not reached

- vonPhilipsborn2011 (von Philipsborn AC, Liu T, Yu JY, Masser C, Bidaye SS, Dickson BJ. Neuron 69:509–522, 2011): full text blocked at cell.com and ScienceDirect (403). The abstract says P1 and pIP10 neurons "mediate the decision to sing" but does not state what activation evoked, so no record was made.
- Sterne2021 (Sterne GR, Otsuna H, Dickson BJ, Scott K. eLife 10:e71679, 2021): read in full (PMC8445619). It contains no activation experiment; Mute appears only as anatomy. Mute's activation result comes from Braun2024.
- Mezzera et al. 2020 Curr Biol 30:3736: abstract only; it reports a DN pair that controls ovipositor extrusion, without an activation result. Not used.
- Zhang N, Simpson JH. iScience 25:103792 (2022), on wPN1: read locally from a PDF that web fetch saved; wPN1 are nerve-cord interneurons, not DNs. Not used.
- Guo et al. 2026 iScience (doi:10.1016/j.isci.2026.114902), Ravindran Nair et al. 2026 Nat Commun (doi:10.1038/s41467-026-72057-9) and Israel and Parnas 2025 Commun Biol (doi:10.1038/s42003-025-09344-6): full texts scanned; no usable adult DN activation result.
- Not reached: Li X, Thieringer K, Gao Y, Murthy M. Curr Biol 2026 (PMC12952713; HTTP 500); par.nsf.gov (connection refused throughout, including the Guo2022 author manuscript, which was later read at cell.com); the Liessem2026 journal version; the Curr Biol version of Buchsbaum2025.
- Supplements not read: Cande2018 Figure 2—source data 1 (50.0 MB; not downloaded, see section F); Feng2020 Supplementary Table 1; Dombrovski2023 Supplementary Table 2; Sapkal2026 Supplementary Tables 1–2; Liessem2025 Supplementary Table 3; Huoviala2020 Fig. S5.

## D. Search and access log

### D1. Extractor

Access lookups for listed sources (not counted as further searches):
- web fetch https://pmc.ncbi.nlm.nih.gov/articles/PMC11186778/ (reCAPTCHA page; no content).
- web fetch https://www.nature.com/articles/s41586-024-07523-9 (redirect to a login service; not followed).
- Europe PMC REST `PMC11186778/fullTextXML` (272 KB); `PMC11186778/supplementaryFiles` (stopped by the 50 MB cap; the bundle holds videos; the partial file was deleted unread; see section F).
- Springer static content `41586_2024_7523_MOESM1_ESM.pdf` (715,590 bytes).
- Europe PMC search `DOI:"10.7554/eLife.34275"`; `DOI:"10.1016/j.cub.2022.01.008"`; free text `Namiki descending neurons flight motor 2022` (the result list showed Cheong et al. 2026 eLife; not opened).
- Europe PMC REST `PMC6031430/fullTextXML` (179 KB); `PMC9206711/fullTextXML` (HTTP 500).
- HEAD only: `FigureS5_Cande_et_al.pdf` (50,029,767 bytes) and `elife-34275-fig2-data1-v2.zip` (45,911,413 bytes). Not downloaded.
- IIIF `elife-34275-fig6-v2.tif/full/2000,/0/default.jpg` (401 KB).
- PMC OAI `GetRecord` 9206711 (129 KB); PMC CDN `nihms-1777912-f0001.jpg` (880 KB); PMC `NIHMS1777912-supplement-2.pdf` (block page); Europe PMC `PMC9206711/supplementaryFiles` (empty archive).
- web search `Namiki 2022 "A population of descending neurons that regulates the flight motor" Table S1 supplementary mmc`.
- web fetch https://authors.library.caltech.edu/records/6pnyp-gnz11 (file list); download `1-s2.0-S0960982222000197-mmc1.pdf` (8,236,146 bytes).
- Built-in browser, to read full texts that reader A could reach only as abstracts: cell.com Guo2022 (S0960-9822(21)01742-5), Sen2017 (S0960-9822(17)30144-6), Lima2005 (S0092-8674(05)00115-7, after a wrong guess S0092-8674(05)00157-7 and a doi.org redirect that did not resolve; the PII came from the Crossref API record for doi:10.1016/j.cell.2005.02.004); science.org Bidaye2014 (paywalled).
- Local reading (no download): `pdftotext` on three PDFs that the readers' web fetches had saved in the assistant's download folder (von Reyn 2014; Zhang and Simpson 2022; McKellar 2019, the last only identified).

Further searches (EXTRACTION.md section 2; 14 of the 15 allowed were used):
1. web search `Drosophila descending neuron optogenetic activation head movement neck yaw`: no DN activation result for head movement.
2. web search `Drosophila descending neurons activation screen behavior 2025`: nothing usable.
3. web search `DNp13 activation ovipositor extrusion descending neuron female rejection`: found Wang2020b. Follow-up lookups: Europe PMC `TITLE:"Circuit and behavioral mechanisms of sexual rejection"`, `TITLE:"Ovipositor extrusion promotes the transition from courtship to copulation"`, `TITLE:"Neural circuit mechanisms of sexual receptivity in Drosophila females"`; DOI core records for the abstracts of Wang2020b, Mezzera 2020 and Wang2021; Janelia publication page (web fetch); doi.org and cell.com web fetch (redirect, 403); Unpaywall API record for doi:10.1016/j.cub.2020.07.083 (placeholder e-mail; bronze open access, PDF 403 to scripts); cell.com full text read in the built-in browser.
4. web search `"sexual rejection by Drosophila females" bioRxiv DNp13 CsChrimson ovipositor extrusion split-GAL4`: no preprint. PMCID lookups PMC7687045 (the listed oviDN paper) and PMC9045819 (not relevant).
5. Europe PMC `DNp13 AND (ovipositor)`: found Li2024. The list also showed Stürner et al. 2025 and its preprint; not opened.
6. Europe PMC `"descending neuron" AND ("head movement" OR "head turning" OR "neck motor") AND (optogenetic OR CsChrimson OR activation) AND Drosophila`: listed sources only, plus connectome papers (not opened).
7. Europe PMC `vpoDN OR "vaginal plate opening" AND descending`: found the vpoDN preprint (Wang2021), read through web fetch at biorxiv.org.
8. Europe PMC `"descending neuron" AND (grooming) AND (hindleg OR "hind leg" OR posterior OR abdomen) AND (activation OR CsChrimson OR optogenetic) AND Drosophila`: found Steinfath2025, Shiozaki2024 and Sapkal2024 (the last scanned later).
9. Europe PMC `"descending neurons" AND Drosophila AND (CsChrimson OR "optogenetic activation") AND (PUB_YEAR:2025 OR PUB_YEAR:2026)`: listed sources plus Guo et al. 2026 (scanned, not used) and Jones et al. 2025 bioRxiv (larval; not opened).
10. Europe PMC `(pMP2 OR pIP10) AND song AND (CsChrimson OR activation) AND "descending"`: found Roemschied2023; Li et al. 2026 Curr Biol not reached (HTTP 500).
11. Europe PMC `("giant fiber" OR DNp11 OR DNp04 OR DNp02) AND (takeoff OR "take-off" OR escape) AND (CsChrimson OR optogenetic) AND Drosophila`: found Gaitanidis2025.
12. Europe PMC `"descending neuron" AND Drosophila AND CsChrimson AND (walking OR turning OR stopping OR backward)`: Ravindran Nair 2026 and Israel and Parnas 2025 scanned, not used.
13. web search `descending neurons control head movements Drosophila optogenetic activation bioRxiv neck motor neurons DN`: no new source; web fetch https://par.nsf.gov/servlets/purl/10384044 refused the connection.
14. web search `2026 Drosophila descending neuron CsChrimson activation evoked behavior bioRxiv split-GAL4 adult`: only a line catalogue (bioRxiv 2025.02.22.639679) and FlyBase allele pages.

Follow-ups on papers the readers named (not new searches): Europe PMC `AUTH:"Buchsbaum" AND DNp03`; `TITLE:"Parallel neuronal ensembles control behavior across sensorimotor levels"`; Europe PMC full-text XML PMC11446846 (Sapkal2024); web fetch of bioRxiv 10.1101/2024.08.22.608914v1.full (Buchsbaum2025) and of 10.64898/2025.12.13.693955v1.full-text at offsets 0 (twice), 100000 and 200000 (Liessem2025). Full-text XML was also fetched for PMC11519493, PMC12559195, PMC11452343, PMC12933626, PMC10600009, PMC12952713 (HTTP 500), PMC12707685, PMC13139495 and PMC12749610.

Name lookups for matching (section 6): EBI Ontology Lookup Service, FlyBase anatomy ontology (`fbbt`), queries `pIP10`, `vpoDN`, `pMP2`, `aSP22`, `aDN1`, `aDN2`, `oviposition descending neuron`, `Mute`, `DNg25`, `DNg28`, `DNae014`, `giant fiber`, `moonwalker descending neuron`, `web neuron`.

### D2. Reader A (single-type sources Bidaye2014 to Dombrovski2023)

web search queries, verbatim:
1. Bidaye Machacek Wu Dickson 2014 Science backward walking moonwalker descending neurons
2. Feng Sen Dickson 2020 eLife ascending SAG neurons moonwalker backward walking decapitated
3. Sen Wu Dickson 2017 Current Biology moonwalker descending neurons visually evoked retreat unilateral
4. Bidaye Laturney Dickson 2020 Neuron two brain pathways initiate distinct forward walking programs P9
5. "Neuronal control of Drosophila walking direction" full text VT50660 TrpA1 MDN MAN
6. Feng Sen Minegishi Dübbert Bockemühl Büschges Dickson 2020 "Distributed control of motor circuits for backward walking" Nature Communications
7. Zacarias Namiki Card Vasconcelos Moita 2018 Nature Communications speed dependent descending control of freezing behavior
8. Hampel Franconville Simpson Seeds 2015 eLife neural circuit mechanism for spatially specific antennal grooming command
9. Bidaye 2014 Science MDN "VT50660" "VT44845" backward walking TrpA1 ring assay pdf
10. "Bidaye" "moonwalker" 2014 science supplementary materials "VT50660" OR "VT050660" MDN-1 split (extended mode)
11. Bidaye Machacek Wu Dickson "walking direction" 2014 pdf filetype:pdf
12. "Moonwalker descending neurons mediate visually evoked retreat in Drosophila" full text
13. Yang Brezovec Serratosa Capdevila Vanderbeck Adachi Mann Wilson 2024 Cell "Fine-grained descending control of steering in walking Drosophila"
14. Rayshubskiy Holtz Bates Vanderbeck Wilson "Neural circuit mechanisms for steering control in walking Drosophila" DNa02 DNa01
15. Guo Zhang Simpson 2022 Current Biology DNg11 DNg12 descending neurons anterior grooming
16. Wang Wang Forknall Patrick Yang Pfeiffer Dickson 2020 Nature neural circuit linking female sexual receptivity egg laying oviDN
17. bioRxiv Guo Simpson "anterior grooming" descending neurons DNg12 head sweeps leg rubs 2021
18. Lima Miesenböck 2005 Cell "Remote control of behavior through genetically targeted photostimulation of neurons" giant fiber escape P2X2
19. von Reyn Williamson Breads Leonardo Card 2014 Nature Neuroscience "A spike-timing mechanism for action selection" giant fiber takeoff
20. Dombrovski Peek Lee Dorkenwald ... Card 2023 Nature "Synaptic gradients transform object location to action" LPLC2 giant fiber
21. Lima Miesenböck 2005 "remote control of behavior" pdf giant fiber "decapitated" "c17" OR "A307" P2X2 caged ATP jump flight
22. biorxiv "Descending neurons coordinate anterior grooming behavior" (allowed domain biorxiv.org)
23. Guo Zhang Simpson "Descending neurons coordinate anterior grooming behavior in Drosophila" cell.com fulltext S0960-9822

Addresses fetched (outcome in brackets): pmc PMC4143233 [Mann Perspective]; pmc PMC6135764 [x2]; science.org doi 10.1126/science.1249964 [403]; Europe PMC search DOI 10.1126/science.1249964; Semantic Scholar API for that DOI; science.org supplement bidaye.sm.pdf [403]; pubmed 24700860 [cookie wall]; flybase FBrf0224613; nature.com s41467-020-19936-x [login redirect]; Europe PMC search DOI 10.1038/s41467-020-19936-x; pmc PMC7710706 [several, offsets 100000 and 55000]; biorxiv 10.1101/2020.07.11.198663v1.full; cell.com S0960-9822(17)30144-6 [403]; Europe PMC search DOI 10.1016/j.cub.2017.02.008 [lite and core]; cell.com pdfExtended S0960-9822(17)30144-6 [403]; sciencedirect S0960982217301446 [403]; biorxiv 10.1101/798439.full.pdf [failed, over 10 MB]; janelia.org Sen 2017 publication page; pmc PMC9435592 [several, offsets 100000 and 50000]; pmc PMC4599031 [reCAPTCHA]; elifesciences.org 08758 [failed]; Europe PMC PMC4599031 fullTextXML [offsets 0 x3, 70000, 100000, 200000]; Europe PMC PMC12778575 fullTextXML [offsets 0 x2, 100000]; Europe PMC search DOI 10.7554/eLife.102230; Europe PMC PMC12279373 fullTextXML [offsets 0, 60000, 100000, 200000]; par.nsf.gov purl 10384044 [refused x3]; par.nsf.gov biblio 10384044 [refused]; Europe PMC search for the Guo2022 title; escholarship 3464q256 [empty]; escholarship qt3464q256.pdf [unparsed; saved by web fetch; it is Zhang and Simpson 2022, not Guo2022]; Europe PMC PMC7687045 fullTextXML [500]; europepmc fulltextRepo nihms-1621591.pdf [403]; pmc PMC7687045 [x3]; pmc PMC9849133 [several, offsets 70000 and 100000]; Europe PMC search DOI 10.1016/j.cell.2005.02.004; cell.com S0092-8674(05)00157-7 [403]; flybase FBrf0187231; Europe PMC search DOI 10.1038/nn.3741; janelia.org spike-timing publication page; janelia.org Library nn.3741.pdf [unparsed; saved by web fetch]; flybase FBrf0252837; Semantic Scholar API for doi:10.1016/j.cub.2021.12.055; cell.com S0960-9822(21)01742-5 [403]; sciencedirect S0960982221017425 [403].

### D3. Reader B (single-type sources Ache2019 to Cao2026)

web search queries, verbatim:
1. Ache Namiki Lee Branson Card 2019 neural basis for looming size and velocity encoding landing Drosophila DNp07 DNp10
2. Ros Omoto Dickinson 2024 descending control of flight Drosophila DNae014 DNb01
3. von Philipsborn 2011 Neuronal control of Drosophila courtship song pIP10 Neuron
4. McKellar Lillvis Bath Fitzgerald Cannon Simpson Dickson threshold-based ordering of sequential actions courtship aSP22
5. Ache Namiki Lee Branson Card "State-dependent decoupling of sensory and motor circuits" Drosophila landing Nature Neuroscience 2019
6. "Neuronal control of Drosophila courtship song" von Philipsborn Liu Yu Masser Bidaye Dickson pdf full text
7. von Philipsborn 2011 pIP10 activation decapitated males song TrpA1 "pIP10" "decapitated"
8. McKellar 2019 "Threshold-Based Ordering of Sequential Actions during Drosophila Courtship" Current Biology PMC
9. McKellar Dickson aSP22 descending neuron courtship bioRxiv ramp-to-threshold proboscis extension abdomen bending foreleg
10. Huoviala Dolan Jefferis "aversive odour processing" Drosophila "descending output" bioRxiv DNp42
11. Sterne Otsuna Dickson Scott 2021 eLife classification and genetic targeting of cell types in the primary taste and premotor center Mute neurons activation
12. "Mute" descending neuron Drosophila subesophageal zone activation behaviour SS47305
13. Croke 2025 DNp03 descending neuron Drosophila activation
14. Liessem Dahlhoff descending neuron Drosophila activation 2025 bioRxiv
15. Dallmann descending neurons Drosophila optogenetic activation 2025 bioRxiv
16. Sapkal descending neurons Drosophila steering walking activation bioRxiv
17. Cao Anderson descending neuron Drosophila activation 2025
18. "DNp03" "flight saccade" Croke Schnell hub collision avoidance 2025
19. "Drosophila DNp03 descending neurons serve as a hub within a flight saccade network"
20. Croke von Reyn DNp03 bioRxiv saccade looming descending neuron optogenetic
21. Liessem Ache descending neurons Drosophila optogenetic activation walking flight
22. Dallmann Tuthill descending neurons Drosophila 2025 activation
23. Sapkal Bidaye descending neuron Drosophila walking 2025
24. Cao Anderson Caltech Drosophila descending neuron aggression OR courtship OR freezing 2025 bioRxiv
25. DNg100 descending neuron forward walking Sapkal Bidaye bioRxiv
26. "2026.04.29.721658" bioRxiv
27. Liessem Dahlhoff Drosophila 2026
28. Dallmann Drosophila descending neuron 2026 Nature OR Science OR Neuron OR "Current Biology" OR eLife
29. Cao Anderson 2026 Drosophila descending neurons
30. Sander Liessem descending neurons bioRxiv
31. Dahlhoff Ache Drosophila descending neuron landing OR walking OR flight
32. Liessem Dahlhoff Ache bioRxiv 2025 Drosophila (extended mode)
33. "Control of walking direction by descending and dopaminergic neurons in Drosophila" Current Biology 2026 Liessem Dahlhoff
34. Cao DJ Anderson bioRxiv 2025 Drosophila descending "aggression" OR "fighting" OR "lunging" OR "wing threat" neurons (extended mode)
35. "Neural control of coordinated wing and leg movements during a terrestrial threat display" Cao Anderson 2026

Addresses fetched (outcome in brackets): pmc PMC10872223 [x4, offset 100000]; pmc PMC7444277 [x3]; cell.com neuron S0896-6273(11)00017-2 [403]; Europe PMC search DOI 10.1016/j.neuron.2011.01.011 [core]; sciencedirect S0896627311000171 [403]; janelia.org neuronal-control-drosophila-courtship-song; imp.ac.at news the-love-song-of-a-fly; scholar.archive.org search [bot check]; Unpaywall API doi:10.1016/j.neuron.2011.01.011 [placeholder e-mail]; cell.com neuron S0896-6273(11)00057-2 [403]; cell.com article S0896627311000572 pdf [403]; pubmed 21315261 [cookie wall]; eutils efetch pubmed 21315261 abstract; Semantic Scholar API doi:10.1016/j.neuron.2011.01.011; cell.com showPdf S0896-6273(11)00057-2 [403]; simpson.mcdb.ucsb.edu McKellar-2019.pdf [unparsed; saved by web fetch]; Europe PMC search DOI 10.1016/j.cub.2018.12.019 [core]; kops.uni-konstanz.de publication 1796fb1b; janelia.org threshold-based-ordering page; core.ac.uk search [403]; Unpaywall API doi:10.1016/j.cub.2018.12.019; sciencedirect S0960982218316518 [403]; eutils efetch pubmed 30661796; r.jina.ai proxy of the McKellar PDF [x4]; biorxiv 10.1101/394403v2.full-text [x3, offset 100000]; biorxiv 10.1101/394403v1.full-text [x2]; elifesciences.org 71679 [error]; Europe PMC search DOI 10.7554/eLife.71679 [core]; pmc PMC8445619 [x3, offset 100000]; elifesciences.org 71679/figures [error]; par.nsf.gov biblio 10655857 [refused]; b2find dataset 9c9e7d26; researchdiscovery.drexel.edu Croke record; Europe PMC search EXT_ID 41389794; mpinb.mpg.de Buchsbaum 2025 news; pmc PMC12977095 [x3, offset 100000]; sicb.org ?p=7965; biozentrum.uni-wuerzburg.de Liessem pages [x3]; thetransmitter.org walking-circuit article [x2]; biorxiv 10.1101/2025.09.12.675944v1 [a connectome-simulation preprint opened while identifying Sapkal2026; see section H]; biorxiv 10.64898/2026.04.29.721658v1 and .full-text [x4, offsets 100000 and 200000]; biorxiv 10.1101/2025.07.22.666129v1.full-text [x5, offsets 100000 and 200000]; chrisjdallmann.com; cell.com S0960-9822(26)00791-8 [403]; Europe PMC search for the Liessem2026 title [core]; biorxiv 10.64898/2026.01.04.697356v1.full-text [x3, offset 100000]; biorxiv 10.1101/2025.10.25.684556v1.full-text [x3, offset 100000]; pmc PMC12633336; r.jina.ai proxy of a cell.com page [bot check].

## E. Judgement calls (one line each)

General
1. Records are one row per source, line, preparation and behaviour; a line's main and secondary behaviours are separate rows.
2. When a source names no main effect and reports a sequence, the first movement in an included class is `main` (section 4); when it reports a single behaviour for a line and preparation, that behaviour is `main`.
3. Preparations outside the four values: tethered flies that were not flying (Ache2019), head-fixed electrophysiology flies (vonReyn2014) and glued, ventral-side-up females (Wang2020b Fig. 2) are coded `ball`, meaning restrained but not in flight; free flight (Croke2025, Buchsbaum2025) is coded `free`; pin-tethered landing assays whose videos say "during flight" (Liessem2025) are coded `flight`.
4. Controls outside the vocabulary (SPARC or mosaic siblings without expression, same-genotype siblings, GFP-instead-of-opsin, non-GF driver lines) are coded `unknown`, with the actual control in `notes`.
5. Method not stated (Huoviala2020, Bidaye2014) is coded `other`; Bidaye2014's preparation is left blank and its `n_dn_types` is `unknown`, so it casts no vote.
6. `n_dn_types` counts DN types only: lines that also label non-DN cells (sensory, brain interneurons, ascending neurons) are `1`. oviDN lines labelling oviDNa and oviDNb are `1`, because EXTRACTION.md treats oviDN as one literature type with several BANC sub-types.
7. Each source votes once among its free-moving single-type main records and once among its restricted ones (majority over lines in each); the free vote is used at step 3 and the restricted vote at step 4. Records with role `weak` or class `uncertain` do not vote.
8. `conflict` is set when, once a primary class exists, the unit's votes name more than one included class in any preparation, or include an excluded class.
9. An unresolved Cande `wing_abdomen` vote is neither an included nor an excluded vote; it does not set `conflict` (DNg11) and, when it is the only included-type vote, the unit is excluded as `ambiguous` (DNg30).
10. Exclusion reasons added to those named in EXTRACTION.md: `no_included_class` (only excluded-class votes, such as `none` or `still`) and `uncertain_only` (only uncertain or weak records).
11. For excluded units, `high_confidence`, `no_gal4_control` and `prep_of_primary` are set to False or blank; `classes_any` still lists the classes reported.
12. `high_confidence` clause 2 (one single-type free study with a no-GAL4 or empty-split control) is applied as worded, without a no-conflict condition.
13. `headless` in `dn_outcomes.csv` lists Braun2024 and Feng2020 results as `source:value`. In `lines.csv` the field is also filled for other sources' headless-preparation rows.
14. Behaviour text stays within 15 words, condensed from the source's wording.

Braun2024
15. Intact flies on the spherical treadmill are coded `ball`; behaviours seen only after decapitation are separate `headless` rows (DNb02 front-leg flexion, role secondary).
16. DNa02 and DNb02 "weakly trigger turning"; this is each line's only intact behaviour, so it is `main`.
17. aDN2's main behaviour is grooming at 41.6 µW, the power the authors used for this line; resting at 21 µW is in the notes.
18. DNp09 freezing in homozygous flies (Methods) is a secondary `still` row.
19. Control coded `no_gal4`: wild type crossed to UAS-CsChrimson.
20. Headless outcome: `lost` where the source says the behaviour was lost or not observed (DNp09, aDN2, aDN1, DNa01, DNa02, DNb02, DNp42); `persisted` for MDN, oviDN, DNg11, Mute and DNg14. For Mute, the text says it persisted but the headless-versus-control test was not significant (P = 0.117, n = 3/5).

Cande2018
21. One record per Figure 6B panel (a type-level estimate averaged over the N lines shown), not per line. The 50 MB line-by-line supplement was not downloaded; line IDs are given only where the text names them.
22. Fixed faintness rule: the red-pixel count (R > 170, G < 100, B < 100) in each panel's map area of the 2000-pixel-wide figure; below 50 is too faint to call (`uncertain`), unless the text or Figs 2 and 4 name the type's behaviour (DNg25 only, count 23). Uncertain: DNg07 (N=5), DNg27, DNp17, DNp03, DNp06, DNg15, DNd02, DNp28 (N=3), DNp27 and the DNa05+DNa07 panel. Callable but borderline (50–100): DNa04+DNa10, DNa07, DNg01, DNg03, DNp07+DNp13.
23. Group to class: Fast, Slow and Broad Locomotion → `all_legs`; Anterior Movements and Anterior Groom → `front_legs`; Slow/Still → `still`; Wing & Abdomen Movements → `wing_abdomen`.
24. `wing_abdomen` resolved from the same paper's text: DNp10 → `wings` (wing flicking, Fig. 4D); DNp29 → `hind_legs` (abdomen grooming, "abdomen stroking"). DNg02 and pIP10 were resolved by other sources' wing votes.
25. DNp01 (P1) is kept as the figure's group, fast locomotion, although the text explains that the jump itself was too fast to detect.
26. DNp09 and DNb01 are `still` (the Slow/Still group); the running and front-leg twitch named in Fig. 4 are secondary rows.
27. Control `no_retinal`; preparation `free` (single males in a 3 cm arena).

Namiki2022
28. No per-line statistics are reported. The 13 lines the text names as having the largest change (ranks 38–50 in Fig. 1E) and SS01074 (named decrease) are `wings`. Lines ranked at or below the empty-split control (ranks 2–25) are `none`. Lines ranked 27–37 are `uncertain`, except the DNg02 lines at ranks 30 and 35, which are `wings` with role `weak` (part of the DNg02 cell-number relationship, Fig. 3).
29. R42B02 is `>1` (DNg02, DNg03 and DNg07–09, per legend). SS02553 is coded `1` (Table S1: DNp17), although Liessem2026 reports that it labels eight neuron types; that record is `uncertain` in any case.

Single-type and further sources
30. McKellar2019: no main effect is named; the ordered sequence is proboscis extension, abdomen bending, foreleg lifting, so abdomen bending is `main` and proboscis extension is a secondary `proboscis` row. The free-moving record reports only proboscis extension.
31. Dombrovski2023 DNp11: no main effect is named; forward leaning precedes takeoff and occurs in most trials, so leaning (`all_legs`) is main and takeoff secondary. DNp04's only reported behaviour, takeoff, is main. DNp02's main behaviour is backward leaning.
32. Wang2021 vpoDN: vaginal plate opening is classed `abdomen`, as a movement of the ovipositor plates.
33. Wang2020b DNp13 Fig. 2 is coded restrained (Video S2 shows glued females); the Fig. 3 courtship assay is `free`.
34. Gaitanidis2025: preparation not stated in the text read; the escape assay is assumed to use untethered flies and is coded `free`.
35. Sapkal2024: the walk-alone conditions in Fig. 2 were read from the traces. P9 alone gave faster forward walking with strong turning (`all_legs`). MDN alone fell to about zero speed, briefly negative, which cannot be called and is coded `uncertain`.
36. Sapkal2026 DNg97 front-leg stepping is classed `all_legs` (stepping), not `front_legs`.
37. Cao2026 DNp60: no main effect is named; wing elevation occurs first and is main, pumps secondary (both `wings`).
38. Liessem2026: DNp17's SPARC-isolated effect is `weak` (the authors attribute the walking phenotype to DopaMeander); the full line is `>1`.
39. Rayshubskiy2025 DNa02: a small average steering bias, coded `weak`.
40. Liessem2025 DNp10 wing raising "in non-flying flies" is coded `free`, from the supplementary legend describing flies walking in an open field.
41. vonReyn2014: somatic current injection that produced no escape is kept as a `none` row (restrained); with the P2X2 row it makes vonReyn2014's restricted vote a tie, which does not affect DNp01.
42. Buchsbaum2025 "DNaX" (VT025718.AD; R56G08.DBD) is the same split line as Ros2024's DNae014, so the two are one unit, DNae014.
43. vonPhilipsborn2011 gives no record: the abstract does not state what activation evoked. Li2024 is kept in `lines.csv` as a two-type line (vpoDN and DNp13).

## F. Data use and side effects

- Metered data. The Europe PMC supplementary bundle for Braun2024 was requested without a known size; the download was stopped by a 50 MB cap, but about 50 MB was transferred before it stopped. The partial file was deleted unread. Other downloads by the extractor came to about 14 MB (PDFs, figures and XML), plus ordinary page loads in the built-in browser. Reader A reports that one failed bioRxiv PDF fetch may have used up to about 10 MB. No single completed download exceeded 10 MB.
- Not downloaded on size grounds: Cande2018 line-by-line supplement (50.0 MB PDF, 45.9 MB zip) and Feng2020 Supplementary Table 1 (44.7 MB).
- A web fetch saved three PDFs on its own in the assistant's download folder for this session (McKellar 2019, 3.4 MB; Zhang and Simpson 2022, 3.5 MB; von Reyn 2014, 1.5 MB). They were left in place; the author may delete them.
- McKellar2019 was read through the r.jina.ai text proxy (reader B); only the public PDF address was sent.
- The built-in browser was used to read open-archive articles at cell.com and the paywalled Science page; no forms, sign-ins or consents were involved.

## G. Matching to BANC types (section 6)

- Exact `cell_type` matches for all DNa/DNb/DNc/DNd/DNg/DNp/DNpe types found, and for MDN and aSP22.
- Family: DNg02 → DNg02_a, _b, _c, _d, _f, _g, _h (the lines' sub-types are not described, so all are listed); DNg12 → DNg12_a to _e; oviDN → oviDNa_a, oviDNa_b, oviDNb, following the EXTRACTION.md examples. MANC also labels other BANC types 'DNg12' (several DNge types) and 'oviDN' (DNpe034, DNpe044, DNpe047); these were not added.
- Synonyms (FlyBase anatomy ontology, checked through OLS): aDN1 = DNg62 (also DNfl008; note that MANC's name DNg62 is also carried by BANC DNge078, which FlyBase lists as aDN2); aDN2 = DNge078; Mute = DNge172; Web = DNg74 (DNg74_a and DNg74_b); giant fibre = DNp01; vpoDN = DNp37 ("adult descending neuron of the posterior brain DNp37").
- Uncertain, hence excluded as `no_banc_match`: pIP10 (only an automatic MANC label `auto:pIP10` on DNp37, which FlyBase lists as vpoDN) and pMP2 (only an automatic male CNS label `auto:pMP2` on DNp36).
- Not found in BANC or as a FlyBase synonym: DNg25, DNg28, DNae014 (and DNaX).

## H. Blinding notes

- No BANC influence file, BANC figure or BANC supplementary data was opened. Braun2024 Supplementary Table 8 was not downloaded (sheet 5 was not used either). No Berg max-flow result, Cheong wiring-versus-phenotype discussion, Stürner predicted function or the shreyansatvik repository was opened; their titles appeared only in search result lists.
- Braun2024's Extended Data Figs 5 and 6 and Fig. 5 legends, named as sources by EXTRACTION.md, state how many other DNs each tested DN contacts in the FAFB brain connectome and use the labels "broadcaster" and "stand-alone". These were seen. They count DN-to-DN contacts; they are not BANC influence scores or effector predictions, and no record used them.
- Wang2020b, Li2024, Steinfath2025, Croke2025 and Sapkal2024 contain short connectome statements (synaptic inputs to DNp13, vpoDN and pIP10; DNg12 and wPN1 contacts onto ascending BRK neurons). Only activation passages were extracted.
- Reader B opened a connectome-simulation preprint (bioRxiv 10.1101/2025.09.12.675944) while identifying Sapkal2026, and saw a Virtual Fly Brain "Mute" annotation citing Stürner et al. 2025. Reader A's search summaries included one connectivity sentence about DNa02 and DNa01, a FlyBase/VFB anatomy description of DNg12, and visual-input wiring in one Dombrovski2023 summary. Both readers report that none of this was used, and none of it was passed to the extractor.
- `P5-banc-influence-vs-behaviour/notes/` was not opened, so the planned agreement check remains valid.
