# S3 calibration list: where the names came from

Compiled 18 October 2026 by a names-only reader for P5 sensitivity analysis S3 (PROTOCOL.md section 7). It lists the descending types that Bates et al. (Nature 2026, doi 10.1038/s41586-026-10735-w) used to choose their "high influence" cut-off in Extended Data Fig. 5e.

## What was read, and what was not

Read (text only):
- Europe PMC full-text XML, https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13518251/fullTextXML (579,239 bytes, SHA-256 `770a7de4a63a55c9eedb43b3da07ccb1edaa041473cfbf1b50b349fa1430e321`). I read the Extended Data Fig. 5 legend (XML `<fig id="Fig11">`) and searched the main text and Methods for any further description of the set.
- htem/BANC-project code at commit `e31a2e26b9937dca72e5ca1c1960df6454d76114` (main, last push 20 July 2026), fetched from raw.githubusercontent.com:
  - `R/figures/panels_body_parts.R` (47,550 bytes, SHA-256 `fc06aeefa108fd1f637d5d3a116d5e11473298198f4a9a65ac18207ddf379d7c`), the script that draws ED Fig. 5d–h.
  - `R/startup/banc-startup.R`, `R/startup/banc-seeds.R`, `R/text/supplemental_data.R` and `R/text/numbers.R`, read only to see where the list comes from.
  - `manuscript/print/supplemental_data/supplemental_data_9.txt` (17,284 bytes, SHA-256 `6d517164e9e371cb5da3e2bcf1a1af3e1881f3dd7c7854752a1f29d3497b3d95`). This is Supplementary Data 9, the authors' literature review of AN/DN functions. Its columns are cell_type, other_names, super_class, cell_function, citations and doi; it holds no influence or connectivity numbers. I checked the columns in the code that writes it (`R/text/supplemental_data.R`, lines 302–314) before opening it.
- P5's own `outcomes/banc_dn_types.csv` (names and neuron counts only), used to check spelling against BANC cell types.

Not opened: no influence parquet or CSV files, no figure images, no source-data tables, and no file of influence or connectivity values. I ran no repository code. Every download was under 1 MB.

What I saw that touches influence: the ED Fig. 5d legend and the comments in `panels_body_parts.R` both state the single cut-off value the authors chose. I saw no influence values for any individual type.

## The list (primary source: ED Fig. 5e legend)

The panel e legend names the cells explicitly, introduced by the words "DNs and ANs used to identify this elbow were". In plain text the citation superscripts run into the names (for example "DNb0250" is DNb02 followed by reference 50). To avoid that, a script parsed the XML and removed the `<xref>` citation elements before splitting the list at commas.

The legend lists 62 cells: 52 descending and 10 ascending.

- **Descending (52), in legend order, as written in `banc_calibration_types.txt`:** DNa02, DNa01, DNa03, DNa11, DNa12, DNa15, DNae003, DNb01, DNb02, DNb05, DNb06, DNb08, DNg02, DNg07, DNg12, DNg13, DNg14, DNg26, DNg55, DNg62, DNg75, DNg79, DNg97, DNg100, DNge011, DNge012, DNge050, DNge078, DNge172, DNp01, DNp02, DNp03, DNp04, DNp06, DNp07, DNp09, DNp10, DNp11, DNp13, DNp15, DNp17, DNp20, DNp22, DNp25, DNp27, DNp37, DNp42, DNp44, DNp47, MDN, oviDNa, oviDNb.
- **One change from the legend:** the legend writes "MDN (DNp50)". The file has `MDN`, because DNp50 is a synonym and MDN is the type name. Supplementary Data 9 (line 79) gives MDN as cell_type with DNp50 as other_names, and BANC's cell type is also MDN.
- **Ascending (10), not in the file:** AN03A001, AN06B011, AN08B134, AN17A026, AN19A018, AN27X004, AN27X005, AN27X008, AN27X017, ANXXX983.

**ED Fig. 5d.** The legend describes three DNs and one AN without naming them. In `panels_body_parts.R`, the plot saved to the supplement folder (lines 622–624, saved at lines 658–660) uses DNa02, DNa15, oviDNb and AN06B011. A version in the "extra" folder (line 561) swaps the AN for AN19A018_d. All three DNs are already in the panel e list, so panel d adds no names.

**Methods.** Neither the Methods nor the main text adds anything to the legend about this set.

## Cross-check against the code

No fixed list of names exists in the repository code. `panels_body_parts.R` (lines 66–112) builds the set at run time from the authors' live SeaTable "functions" table (loaded in `banc-startup.R`, lines 620–629). It keeps types that meet all of these:
- super class ascending or descending;
- a non-empty modality and citations, with no "putative" in the citations;
- at least one modality among 11 allowed values (lines 68–70).

It then keeps only the types that have cached influence results (line 121). I could not reach the SeaTable table, which needs a login. Supplementary Data 9 is written from the same table, so I applied the same filter to it with my own script.

Results:
- **Ascending:** the 10 that pass are exactly the 10 in the legend.
- **Descending, legend types the filter does not pass:**
  - DNp25 and DNp44 are absent from Supplementary Data 9.
  - DNp27 is listed there as "neuromodulatory", which is not an allowed modality (line 81).
- **Descending, types that pass the filter but are not in the legend:**
  - DNge053 (BDN1, Sapkal et al. 2024; line 53)
  - DNa04 (Brezovec et al. 2024; line 121)
  - oviDNa_a and oviDNa_b, which are listed next to oviDNa (lines 86–88)

So 49 of the 52 legend descending names pass the filter applied to the repository snapshot. The SeaTable table is live, and the repository copy is from later than the paper's figure, so these differences most likely reflect later edits to the table. The published legend is taken as authoritative. DNge053 and DNa04 are not in the file.

## Matching to P5's BANC names: needs a decision

`analyse.py --calibration` matches names exactly against the `banc_types` of each unit. Against the cell_type column of `outcomes/banc_dn_types.csv`, 48 of the 52 names match exactly. Four do not. BANC's influence code seeds AN/DN types by `cell_sub_type` (`banc-seeds.R`, lines 13 and 143), so the legend names are probably v888 sub-type labels.

| Legend name | P5 BANC cell types that probably correspond | Evidence and caveat |
| --- | --- | --- |
| DNg02 | DNg02_a, DNg02_b, DNg02_c, DNg02_d, DNg02_f, DNg02_g, DNg02_h | Shared prefix. In BANC's crosswalk columns the DNg02 name also touches other types (for example DNg03), so this is the narrow reading. |
| DNg12 | DNg12_a, DNg12_b, DNg12_c, DNg12_d, DNg12_e | Shared prefix. The MANC name DNg12 also appears for BANC DNge019, DNge020 and DNge028. |
| oviDNa | oviDNa_a, oviDNa_b | Supplementary Data 9 lists both (lines 86–87). It gives oviDNb as the other name of oviDNa_b. |
| DNa12 | aSP22 | Supplementary Data 9 (line 120) gives aSP22 as DNa12's other name, and BANC has a descending type aSP22. BANC's hemibrain column for aSP22 reads DNa08, so this match is less certain. |

`banc_calibration_types.txt` keeps the four names exactly as published. As it stands, the S3 run will not exclude units typed DNg02_*, DNg12_*, oviDNa_* or aSP22. Whether to add the BANC names above is a matching decision for the protocol's author, to be logged with a date.

## Confidence and gaps

- **Completeness of the published list: high.** The legend lists every cell rather than giving examples. It was parsed from the XML, and the ascending part agrees exactly with the authors' own filter applied to Supplementary Data 9. "About 50" in the task brief corresponds to 62 cells: 52 descending and 10 ascending.
- **Matching to P5 types: moderate for the four names above.** The other 48 match exactly.
- **Not checked:**
  - the bioRxiv version's legend and the Nature web page (the Europe PMC version of record was used);
  - the live SeaTable functions table, which needs a login;
  - the v888 `cell_sub_type` values themselves, which sit in the large BANC metadata (Supplementary Data 2, 31.7 MB) and would show which neurons each legend name covered.

## Matching decision (P5 protocol author, 18 October 2026, 20:50)

The four legend names without an exact BANC cell type refer to the same literature types the sealed outcome table already matched by its synonym and family rules (outcomes/EXTRACTION.md, section 6). The same correspondence is used here:
- DNg02 → the BANC types of the sealed unit DNg02;
- DNg12 → DNg12_a to DNg12_e, as for the sealed unit DNg12;
- oviDNa → oviDNa_a and oviDNa_b;
- DNa12 → aSP22 (the sealed unit aSP22; Supplementary Data 9 gives aSP22 as DNa12's other name).

`banc_calibration_types_mapped.txt` is the list S3 uses. `banc_calibration_types.txt` keeps the names exactly as published. The decision was logged before the S3 re-run.
