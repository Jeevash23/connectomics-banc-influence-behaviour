# Records from the further readers' extraction (reader B: listed sources 7-17 of EXTRACTION.md section 2) and from
# incidental finds checked by the extractor (Sapkal2024, Buchsbaum2025, Liessem2025).
# Values mapped to the frozen vocabulary; departures are explained in notes and in EXTRACTION-LOG.md.
COLS = ["source","dn_name","line","n_dn_types","method","prep","control","behaviour_text","class","role",
        "where","access","headless","notes"]
R = []
def rec(**k):
    d = {c: "" for c in COLS}
    d.update(k)
    assert set(d) == set(COLS), set(d) ^ set(COLS)
    R.append(d)
def cl(c): return {"class": c}

# ---- Ache2019: Ache JM, Namiki S, Lee A, Branson K, Card GM. Nat Neurosci 22:1132-1139 (2019). PMC7444277 ----
A = dict(source="Ache2019", method="CsChrimson", control="empty_split", access="full_text")
TNF = "Tethered but not flying, legs free, no substrate; coded 'ball' (restrained, not flight)."
rec(**A, dn_name="DNp10", line="SS01608", n_dn_types="1", prep="flight", behaviour_text="landing-like extensions of all six legs",
    **cl("all_legs"), role="main", where="Fig. 1e; Fig. 2j-k; Supp. Fig. 3", headless="", notes="Only DNp07 and DNp10 drove landing among 133 lines screened in tethered flight (others not named).")
rec(**A, dn_name="DNp07", line="SS01549 (DNp07-split-GAL4-2)", n_dn_types="1", prep="flight", behaviour_text="landing-like extensions of all six legs",
    **cl("all_legs"), role="main", where="Fig. 1e; Supp. Fig. 3; Supp. Video 1", headless="", notes="Line used to exclude faint second-DN expression in line -1.")
rec(**A, dn_name="DNp07", line="SS02276 (DNp07-split-GAL4-1)", n_dn_types=">1", prep="flight", behaviour_text="leg extension amplitude graded with estimated spike rate",
    **cl("all_legs"), role="main", where="Fig. 2j-k; Supp. Fig. 7", headless="", notes="Line also faintly labels a second DN (source). Line assignment inferred from Methods.")
rec(**A, dn_name="DNp07", line="SS02276 (DNp07-split-GAL4-1)", n_dn_types=">1", prep="ball", behaviour_text="landing-like extensions of all six legs",
    **cl("all_legs"), role="main", where="Results; Supp. Videos 6-7", headless="", notes=TNF)
rec(**A, dn_name="DNp07", line="SS02276 (DNp07-split-GAL4-1)", n_dn_types=">1", prep="ball", behaviour_text="flight often started at longer latency",
    **cl("wings"), role="secondary", where="Results", headless="", notes=TNF+" Authors suggest startle or polysynaptic effect.")
rec(**A, dn_name="DNp10", line="SS01608", n_dn_types="1", prep="ball", behaviour_text="landing-like extensions of all six legs",
    **cl("all_legs"), role="main", where="Results; Supp. Videos 6-7", headless="", notes=TNF)
rec(**A, dn_name="DNp10", line="SS01608", n_dn_types="1", prep="ball", behaviour_text="flight started at longer latency, less reliably",
    **cl("wings"), role="secondary", where="Results", headless="", notes=TNF+" Authors suggest startle or polysynaptic effect.")

# ---- Ros2024: Ros IG, Omoto JJ, Dickinson MH. Curr Biol 34:531-540.e5 (2024). PMC10872223 ----
RS = dict(source="Ros2024", method="CsChrimson", prep="flight", access="full_text", headless="")
rec(**RS, dn_name="DNae014", line="VT025718.AD; R56G08.DBD", n_dn_types="1", control="none",
    behaviour_text="unilateral two-photon excitation elicited a saccade to the same side", **cl("wings"), role="main", where="Fig. 3A-C",
    notes="Bilateral expression, focal unilateral excitation; no control described. Line 'quite sparse'.")
rec(**RS, dn_name="DNae014", line="VT025718.AD; R56G08.DBD (SPARC, stochastic unilateral)", n_dn_types="1", control="unknown",
    behaviour_text="syndirectional saccades (wingstroke amplitude asymmetry)", **cl("wings"), role="main", where="Fig. 3D-G, 3I",
    notes="Control: SPARC flies expressing in neither target cell (not a listed control type).")
rec(**RS, dn_name="DNb01", line="SS02383 (SPARC, stochastic unilateral)", n_dn_types="1", control="unknown",
    behaviour_text="syndirectional saccades, smaller and slower than DNae014", **cl("wings"), role="main", where="Fig. 3H-I",
    notes="Control: SPARC non-expressing flies. Line 'very sparse'; off-target ocellar-ganglion or PI neuron.")

# ---- McKellar2019: McKellar CE, Lillvis JL, Bath DE, Fitzgerald JE, Cannon JG, Simpson JH, Dickson BJ. Curr Biol 29:426-434.e6 (2019) ----
# Source names no main effect; ordered sequence PE -> abdomen bending -> foreleg lifting, so abdomen bending is main.
MK = dict(source="McKellar2019", dn_name="aSP22", n_dn_types="1", method="CsChrimson", control="no_gal4;parental", access="full_text")
mkn = "Line labels aSP22 plus a few extra brain cells, none in the VNC. Source names no main effect."
rec(**MK, line="aSP22-SS1", prep="free", behaviour_text="proboscis extension, more potent in males than females", **cl("proboscis"),
    role="secondary", where="Fig. 1A", headless="", notes=mkn+" Open field.")
for txt, c, role, wh in [("proboscis extension (first in ordered sequence)","proboscis","secondary","Fig. 1I; Fig. 3D-E"),
                         ("abdomen bending (second in ordered sequence)","abdomen","main","Fig. 1J; Fig. 3D-E"),
                         ("early simultaneous movement of all legs in the same direction","all_legs","secondary","Fig. 1K; Video S3"),
                         ("foreleg lifting (third in ordered sequence)","front_legs","secondary","Fig. 1L; Fig. 3D-E")]:
    rec(**MK, line="aSP22-SS1 and aSP22-SS2", prep="flight", behaviour_text=txt, **cl(c), role=role, where=wh, headless="",
        notes=mkn+" Tethered preparation as reported by the extraction; main = first included-class movement of the sequence.")
rec(**MK, line="aSP22-SS1 and aSP22-SS2", prep="headless", behaviour_text="abdomen bending, sexually dimorphic", **cl("abdomen"),
    role="main", where="Fig. 3B", headless="persisted", notes=mkn+" Decapitated.")
rec(**MK, line="aSP22-SS1 and aSP22-SS2", prep="headless", behaviour_text="foreleg movements", **cl("front_legs"),
    role="secondary", where="Fig. 3C", headless="persisted", notes=mkn+" Decapitated.")
rec(**MK, line="aSP22-SS1 and aSP22-SS2", prep="headless", behaviour_text="posture change, body moved away from the ground", **cl("other"),
    role="secondary", where="Fig. S2A", headless="persisted", notes=mkn+" Decapitated.")

# ---- Huoviala2020: Huoviala P, Dolan MJ, ... Jefferis GSXE. bioRxiv 10.1101/394403 v2 (2020) ----
HU = dict(source="Huoviala2020", dn_name="DNp42", line="SS57807 and two other sparse DNp42 lines (pooled)", n_dn_types="1",
          method="other", prep="free", control="unknown", access="full_text", headless="")
rec(**HU, behaviour_text="light activation triggered a consistent backing up phenotype", **cl("all_legs"), role="main", where="Fig. 4F",
    notes="FlyPEZ assay; effector and the other two lines named only in Fig. S5 (not read). Lines described as sparse DNp42 lines.")
rec(**HU, behaviour_text="occasional take-off, similar to looming responses", **cl("takeoff"), role="weak", where="Results (Fig. 4F)",
    notes="No rate given.")

# ---- Croke2025: Croke H, Jang H, Ludlow BK, ... von Reyn CR. Curr Biol 36:133-150.e5 (online Dec 2025). PMC12977095 ----
CR = dict(source="Croke2025", dn_name="DNp03", method="CsChrimson", access="full_text", headless="")
uni = "DNp03 split R29F12 x R88C07 (BDSC 75916), hs-FLP stochastic unilateral"
rec(**CR, line=uni, n_dn_types="1", prep="flight", control="unknown",
    behaviour_text="ipsilateral wingbeat amplitude up, contralateral down: fictive saccade", **cl("wings"), role="main", where="Fig. 4A-E; Video S1",
    notes="Control: matched flies with no CsChrimson in either DNp03.")
rec(**CR, line=uni, n_dn_types="1", prep="flight", control="unknown",
    behaviour_text="head turn away from the activated side", **cl("neck"), role="secondary", where="Fig. 4F", notes="Head yaw.")
rec(**CR, line="SS01559", n_dn_types="1", prep="flight", control="no_retinal",
    behaviour_text="increase in both wingbeat amplitudes; no left-right difference", **cl("wings"), role="main", where="Fig. 6A-D; Video S4",
    notes="Bilateral activation. Key Resources Table names the split R29F12-x-R88C07; text does not say it equals SS01559.")
rec(**CR, line="SS01559", n_dn_types="1", prep="free", control="empty_split",
    behaviour_text="free flight: both wing stroke amplitudes increased; flies turned", **cl("wings"), role="main", where="Fig. 6E-I; Video S5",
    notes="Control SS01062 > CsChrimson.")
rec(**CR, line="SS01559", n_dn_types="1", prep="free", control="empty_split",
    behaviour_text="free flight: flies pitched up and increased roll and yaw", **cl("wings"), role="secondary", where="Fig. 6K-M", notes="")

# ---- Liessem2026: Liessem S, Dahlhoff S, ... Ache JM. Curr Biol 36:3808-3822.e6 (2026); read as bioRxiv 10.1101/2025.07.22.666129 v1 ----
rec(source="Liessem2026", dn_name="DNp17", line="SS02553", n_dn_types=">1", method="CsChrimson", prep="free", control="empty_split",
    behaviour_text="increased forward walking speed and curve walking", **cl("all_legs"), role="main", where="Fig. 2A-H; Fig. S2A-B",
    access="full_text", headless="", notes="Line labels 8 neuron types including non-DN DopaMeander; authors attribute the phenotype to DopaMeander, not DNp17.")
rec(source="Liessem2026", dn_name="DNp17", line="SS02553 + SPARC2-CsChrimson (DNp17 without DopaMeander)", n_dn_types="1", method="CsChrimson",
    prep="free", control="unknown", behaviour_text="broad range of forward velocities, median about 5 mm/s", **cl("all_legs"), role="weak",
    where="Fig. 3D-E", access="full_text", headless="", notes="Slower than flies co-labelled for DopaMeander. Control: siblings with no CNS expression.")

# ---- Dallmann2026: Dallmann CJ, Mukthar Iqbal F, ... Ache JM. bioRxiv 10.64898/2026.01.04.697356 v1 (2026) ----
rec(source="Dallmann2026", dn_name="MDN", line="MDN line (Supp. Table 2, not read)", n_dn_types="1", method="CsChrimson", prep="free",
    control="empty_split", behaviour_text="MDN-activated flies always walked backward, unable to cross the gap", **cl("all_legs"), role="main",
    where="Fig. 5c,d; Supp. Fig. 5a,c", access="full_text", headless="", notes="Gap-crossing assay, wings clipped. Line not named in main text.")

# ---- Sapkal2026: Sapkal N, Kumar DS, Sunke S, Mancini N, Murakami K, Bidaye SS. bioRxiv 10.64898/2026.04.29.721658 v1 (2026) ----
SP = dict(source="Sapkal2026", method="CsChrimson", control="unknown", access="full_text")
spn = "Line specificity not stated in main text; controls in Supp. Table 1 (not read)."
rec(**SP, dn_name="DNg100 (BDN2)", line="VT058557-p65ADZp; R85F12-ZpGDBD", n_dn_types="1", prep="headless",
    behaviour_text="forward stepping in all six legs on ball, slippery surface and in air", **cl("all_legs"), role="main",
    where="Fig. 1b-e; Fig. 2b-f; Ext. Data Fig. 1c", headless="persisted", notes=spn)
rec(**SP, dn_name="DNg100 (BDN2)", line="VT058557-p65ADZp; R85F12-ZpGDBD", n_dn_types="1", prep="ball",
    behaviour_text="head-intact flies: forward walking, never faster than about 8 mm/s", **cl("all_legs"), role="main",
    where="Ext. Data Fig. 7e", headless="", notes=spn+" Substrate presumed ball.")
rec(**SP, dn_name="DNg100 (BDN2)", line="VT058557-p65ADZp; R85F12-ZpGDBD + hsFlp stochastic unilateral", n_dn_types="1", prep="headless",
    behaviour_text="unilateral activation: ipsilateral stepping in all legs on the ball", **cl("all_legs"), role="secondary",
    where="Fig. 3g-h; Ext. Data Fig. 5", headless="persisted", notes=spn)
rec(**SP, dn_name="DNg97 (oDN1)", line="DNg97 line (Supp. Table 2, not read)", n_dn_types="1", prep="headless",
    behaviour_text="forward stepping, all six legs on the ball", **cl("all_legs"), role="main", where="Fig. 1d-e; Ext. Data Fig. 1c",
    headless="persisted", notes=spn)
rec(**SP, dn_name="DNg97 (oDN1)", line="DNg97 line (Supp. Table 2, not read)", n_dn_types="1", prep="headless",
    behaviour_text="in air or on slippery surface: mainly front-leg stepping", **cl("all_legs"), role="secondary", where="Fig. 1d-e; Fig. 2g; Fig. 3e",
    headless="persisted", notes=spn+" Stepping (locomotor), so all_legs rather than front_legs.")
rec(**SP, dn_name="MDN", line="MDN line (Supp. Table 2, not read)", n_dn_types="1", prep="headless",
    behaviour_text="backward stepping, all six legs slowly on the ball", **cl("all_legs"), role="main", where="Fig. 1d-e; Ext. Data Fig. 11a",
    headless="persisted", notes=spn)
rec(**SP, dn_name="MDN", line="MDN line (Supp. Table 2, not read)", n_dn_types="1", prep="headless",
    behaviour_text="sensory-deprived: mainly hind-leg backward stepping", **cl("all_legs"), role="secondary", where="Fig. 2h; Fig. 3f",
    headless="persisted", notes=spn)
for dn in ["DNg16", "DNg55 (BDN3)", "DNg75 (cDN1)"]:
    rec(**SP, dn_name=dn, line=f"{dn.split()[0]} line (Supp. Table 2, not read)", n_dn_types="1", prep="headless",
        behaviour_text="alone did not induce walking", **cl("none"), role="main", where="Ext. Data Fig. 7e", headless="",
        notes=spn+" Tested headless only.")
for combo, txt in [("DNg100 + DNg97","large increases in velocity, stepping frequency and tripod coordination"),
                   ("DNg100 + DNg75","higher stepping frequency and tripod coordination"),
                   ("DNg100 + DNg55","more variable; higher stepping frequency, lower tripod coordination"),
                   ("DNg100 + DNg16","no speed-up; slight decrease versus DNg100 alone")]:
    rec(**SP, dn_name=combo, line="combined split drivers (Ext. Data Fig. 7d)", n_dn_types=">1", prep="headless",
        behaviour_text=txt, **cl("all_legs"), role="main", where="Fig. 4; Ext. Data Fig. 7", headless="persisted", notes="Two DN types co-activated.")

# ---- Cao2026: Cao S, Anderson DJ. bioRxiv 10.1101/2025.10.25.684556 v1 (2025); PMC12633336. Listed as 'Cao and Anderson 2026'. ----
CA = dict(source="Cao2026", method="CsChrimson", prep="free", control="unknown", access="full_text", headless="")
can = "Males, freely moving, one per well. Empty split named in Methods but not tied to these panels."
rec(**CA, dn_name="DNpe050", line="DNpe050-split1 + Otd-FLP", n_dn_types="1", behaviour_text="stable wing elevation in about 10-15% of flies",
    **cl("wings"), role="main", where="Fig. 2D; Fig. S2C-D", notes=can+" Line labels 1 DN plus 2-3 off-target neurons; low penetrance; 40 Hz.")
rec(**CA, dn_name="DNpe050", line="DNpe050-split1 + Otd-FLP", n_dn_types="1", behaviour_text="at 2 Hz few wing elevation bouts, no pumps",
    **cl("wings"), role="weak", where="Fig. 4Bi, 4Ci", notes=can)
rec(**CA, dn_name="DNp60", line="DNp60-split1", n_dn_types="1", behaviour_text="wing elevation early in stimulation, about 25% of flies",
    **cl("wings"), role="main", where="Fig. 3; Fig. S3C", notes=can+" Source names no main; wing elevation is the first movement.")
rec(**CA, dn_name="DNp60", line="DNp60-split1", n_dn_types="1", behaviour_text="pumps: transient bilateral wing extension towards 90 degrees, about 50% of flies",
    **cl("wings"), role="secondary", where="Fig. 3A-E; Fig. S3B-C", notes=can)
rec(**CA, dn_name="DNpe050 + DNp60", line="DNpe050-split1 + DNp60-split1 (also DNp60-split2 SS33004)", n_dn_types=">1",
    behaviour_text="sustained wing elevation and pumps, supra-linear", **cl("wings"), role="main", where="Fig. 4A-E; Fig. S4A-D", notes=can)

# ---- Sapkal2024: Sapkal N, Mancini N, Kumar DS, Spiller N, ... Bidaye SS. Nature 634 (2024). doi:10.1038/s41586-024-07854-7. PMC11446846 ----
rec(source="Sapkal2024", dn_name="DNp09 (P9)", line="P9 split-GAL4 (genotype in Supp. Table 1, not read)", n_dn_types="1", method="CsChrimson",
    prep="free", control="unknown", behaviour_text="walk-alone condition: faster forward walking with strong turning", **cl("all_legs"), role="main",
    where="Fig. 2b,e,h,k; Supp. Video 3", access="full_text", headless="",
    notes="Reference condition in walk-halt co-activation experiments; statistics against a genetic-background control. Behaviour read from Fig. 2 traces.")
rec(source="Sapkal2024", dn_name="MDN", line="MDN split-GAL4 (genotype in Supp. Table 1, not read)", n_dn_types="1", method="CsChrimson",
    prep="free", control="unknown", behaviour_text="uncertain: walk-alone velocity fell to about zero, briefly negative", **cl("uncertain"), role="main",
    where="Fig. 2a,d", access="full_text", headless="", notes="Trace cannot distinguish slow backward walking from stopping.")

# ---- Buchsbaum2025: Buchsbaum E, Schnell B. Curr Biol (2025) doi:10.1016/j.cub.2024.12.001; read as bioRxiv 10.1101/2024.08.22.608914 v1 ----
BU = dict(source="Buchsbaum2025", method="CsChrimson", prep="free", control="empty_split", access="full_text", headless="")
rec(**BU, dn_name="DNp03", line="SS01081", n_dn_types="1", behaviour_text="strong increase in angular velocity; a complete saccade in free flight",
    **cl("wings"), role="main", where="Fig. 4B,C", notes="Bilateral activation, 300 ms; no turning-direction bias.")
rec(**BU, dn_name="DNaX", line="VT025718.AD; R56G08.DBD", n_dn_types="1", behaviour_text="similar saccade-like turns, slightly different time course",
    **cl("wings"), role="main", where="Fig. 4B,C", notes="Same split line as Ros2024's DNae014.")

# ---- Liessem2025: Liessem S, Asinof SK, Nern A, Sumathipala M, ... bioRxiv 10.64898/2025.12.13.693955 v1 (2025) ----
LI = dict(source="Liessem2025", method="CsChrimson", control="empty_split", access="full_text", headless="")
lin = "Pin-tethered flies; supplementary video legends say 'during flight'. Line IDs in Supp. Table 3 (not read)."
for dn, ln in [("DNp07","DNp07_1 and DNp07_2"),("DNp10","DNp10 line"),("DNp47","DNp47 line"),("DNg79","DNg79 line")]:
    rec(**LI, dn_name=dn, line=ln, n_dn_types="1", prep="flight", behaviour_text="classic landing response: landing-like leg extension",
        **cl("all_legs"), role="main", where="Fig. 1E-G; Fig. 2A-B,F-G", notes=lin)
rec(**LI, dn_name="DNb05", line="DNb05 lines", n_dn_types="1", prep="flight", behaviour_text="did not elicit landing responses",
    **cl("none"), role="main", where="Fig. 1F-G; Video S6", notes=lin+" Only landing was scored.")
rec(**LI, dn_name="DNp07", line="DNp07_1 and DNp07_2", n_dn_types="1", prep="flight", behaviour_text="markedly reduced wingbeat frequency; flight ceased in 6/19 flies",
    **cl("wings"), role="secondary", where="Fig. 2J-K", notes=lin)
rec(**LI, dn_name="DNp07", line="DNp07_1 and DNp07_2", n_dn_types="1", prep="flight", behaviour_text="significant downward deflection of the abdomen",
    **cl("abdomen"), role="secondary", where="Fig. 2M", notes=lin)
rec(**LI, dn_name="DNp10", line="DNp10 line", n_dn_types="1", prep="flight", behaviour_text="downward deflection of the abdomen, lesser than DNp07",
    **cl("abdomen"), role="secondary", where="Fig. 2M", notes=lin)
rec(**LI, dn_name="DNg79", line="DNg79 line", n_dn_types="1", prep="flight", behaviour_text="lifts its front legs above its head",
    **cl("front_legs"), role="secondary", where="Fig. 4D", notes=lin)
rec(**LI, dn_name="DNg79", line="DNg79 line", n_dn_types="1", prep="flight", behaviour_text="downward deflection of the abdomen, lesser than DNp07",
    **cl("abdomen"), role="secondary", where="Fig. 2M", notes=lin)
rec(**LI, dn_name="DNp10", line="DNp10 line", n_dn_types="1", prep="free", behaviour_text="activation of DNp10, but not DNp07, caused flies to raise their wings",
    **cl("wings"), role="main", where="Fig. S2-2G; Video S9", notes="Non-flying flies; legend describes flies walking in an open field.")

# =================== Reader A sources (listed sources 1-13), with full texts reached by the extractor where noted ===================
# ---- Bidaye2014: Bidaye SS, Machacek C, Wu Y, Dickson BJ. Science 344:97-101 (2014). Paywalled; abstract only ----
rec(source="Bidaye2014", dn_name="MDN", line="not named in abstract", n_dn_types="unknown", method="other", prep="", control="unknown",
    behaviour_text="MDN activity sufficient to trigger backward walking when flies would otherwise walk forward", **cl("all_legs"),
    role="main", where="Abstract", access="abstract_only", headless="",
    notes="Full text paywalled (checked in browser). Method, line and preparation not stated in the abstract; FlyBase lists UAS-TrpA1 among constructs. n_dn_types left unknown, so the record does not vote.")

# ---- Feng2020: Feng K, Sen R, Minegishi R, Dubbert M, Bockemuhl T, Buschges A, Dickson BJ. Nat Commun 11:6166 (2020). PMC7710706 ----
F = dict(source="Feng2020", dn_name="MDN", n_dn_types="1", method="CsChrimson", access="full_text")
rec(**F, line="MDN-1-GAL4", prep="ball", control="none", behaviour_text="red light triggered backward walking; hindleg joint phases reversed",
    **cl("all_legs"), role="main", where="Fig. 1b-h", headless="", notes="Within-fly comparison with spontaneous forward walking; N=7.")
rec(**F, line="MDN > CsChrimson (genotype in Supp. Table 1, not read)", prep="headless", control="none",
    behaviour_text="activating severed VNC projections of MDNs induces backward walking, exaggerated hindleg movements",
    **cl("all_legs"), role="main", where="Supp. Fig. 5; Fig. 7 control trials", headless="persisted",
    notes="Decapitated vs intact (N=7 each). Decapitated flies walked backward steadily for the whole 25 s light.")
rec(**F, line="MDN split-LexA > CsChrimson", prep="free", control="none", behaviour_text="robust backward walking upon MDN activation",
    **cl("all_legs"), role="main", where="Fig. 4b; Supp. Fig. 3b", headless="",
    notes="Fly Bowl, about 25 flies per arena; the 'empty GAL4' group of that screen also carries MDN activation, so no activation control.")

# ---- Sen2017: Sen R, Wu M, Branson K, Robie A, Rubin GM, Dickson BJ. Curr Biol 27:766-771 (2017). Full text read in browser (cell.com open archive) ----
rec(source="Sen2017", dn_name="MDN", line="MDN-1, MDN-2 and MDN-3 split-GAL4", n_dn_types="1", method="CsChrimson", prep="free", control="empty_split",
    behaviour_text="slower, straight or slightly curved backward walking until the end of stimulation", **cl("all_legs"), role="main",
    where="Fig. 1A-D; Movie S1", access="full_text", headless="",
    notes="Three lines labelling the identical MDN cells; control empty GAL4 vector > CsChrimson. Optogenetic fly chamber (Supplemental Procedures not read); flies tracked for translational and angular velocity.")
rec(source="Sen2017", dn_name="MDN", line="MDN-1-GAL4 hs-FLP stochastic subsets", n_dn_types="1", method="CsChrimson", prep="free", control="none",
    behaviour_text="asymmetric activation favoured backward turning to the contralateral side", **cl("all_legs"), role="secondary",
    where="Fig. 4", access="full_text", headless="", notes="Backward translation scaled with the number of MDNs activated.")

# ---- Bidaye2020: Bidaye SS, Laturney M, Chang AK, Liu Y, Bockemuhl T, Buschges A, Scott K. Neuron 108:469-485.e8 (2020). PMC9435592 ----
BD = dict(source="Bidaye2020", dn_name="DNp09", method="CsChrimson", prep="free", access="full_text", headless="")
bdn = "SS01540 labels DNp09 (P9) 'and a few additional neurons' (source)."
rec(**BD, line="SS01540", n_dn_types="1", control="no_gal4", behaviour_text="walking initiation; forward walking with a strong turning component",
    **cl("all_legs"), role="main", where="Fig. 1C", notes=bdn+" Dusted (grooming) females; control UAS-CsChrimson x w1118.")
rec(**BD, line="SS01540", n_dn_types="1", control="no_gal4", behaviour_text="copulating females reliably initiated walking while conjoined with the male",
    **cl("all_legs"), role="secondary", where="Fig. 1D", notes=bdn)
rec(**BD, line="SS01540 > stop > CsChrimson (stochastic mosaic)", n_dn_types="1", control="none",
    behaviour_text="unilateral P9: forward walking with ipsilateral turns", **cl("all_legs"), role="main", where="Fig. 2C-E",
    notes="Comparison across mosaic classes.")
rec(**BD, line="P9S2 (second P9 split line)", n_dn_types="1", control="unknown",
    behaviour_text="walking initiation with a strong turning component, like SS01540", **cl("all_legs"), role="main", where="Fig. S2E",
    notes="Shares no off-target cells with SS01540 (source).")
rec(**BD, line="SS01540 and P9S2, males", n_dn_types="1", control="unknown", behaviour_text="similar walking initiation phenotypes in males",
    **cl("all_legs"), role="secondary", where="Fig. S2H-I", notes="")
rec(**BD, line="one of four P9 driver/reporter combinations", n_dn_types="1", control="unknown",
    behaviour_text="freezing observed in only one genotype after activation", **cl("still"), role="weak", where="Fig. S2F",
    notes="Authors unsure whether due to high expression or off-target cells.")

# ---- Zacarias2018: Zacarias R, Namiki S, Card GM, Vasconcelos ML, Moita MA. Nat Commun 9:3697 (2018). PMC6135764 ----
ZA = dict(source="Zacarias2018", dn_name="DNp09", line="SS01540", n_dn_types="1", method="CsChrimson", prep="free", access="full_text", headless="")
zan = "Source notes weak off-target labelling in FlyLight images."
rec(**ZA, control="no_retinal", behaviour_text="activation triggered freezing in 61.5% of trials", **cl("still"), role="main", where="Fig. 6a-c",
    notes=zan+" 80 test vs 72 no-retinal control flies.")
rec(**ZA, control="no_retinal", behaviour_text="initial increase in walking speed (running) preceding freezing", **cl("all_legs"), role="secondary",
    where="Fig. 6d", notes=zan)
rec(**ZA, control="no_retinal", behaviour_text="jumps at light offset in test but not control flies", **cl("takeoff"), role="weak", where="Fig. 6e", notes=zan)
rec(**ZA, control="none", behaviour_text="closed loop: freezing probability highest at low walking speed", **cl("still"), role="secondary",
    where="Fig. 6f-g", notes=zan)

# ---- Hampel2015: Hampel S, Franconville R, Simpson JH, Seeds AM. eLife 4:e08758 (2015). PMC4599031 ----
HA = dict(source="Hampel2015", prep="free", access="full_text", headless="")
han = "Control: AD/DBD elements without enhancers (empty split). TrpA1 at 30-31 C."
rec(**HA, dn_name="aDN1", line="aDN1-spGAL4-1", n_dn_types="1", method="TrpA1", control="empty_split",
    behaviour_text="antennal grooming (4.8% of time)", **cl("front_legs"), role="main", where="Fig. 2B", notes=han+" Much weaker than brain-interneuron lines.")
for ln in ["aDN2-spGAL4-2", "aDN2-spGAL4-3", "aDN2-spGAL4-4"]:
    rec(**HA, dn_name="aDN2", line=ln, n_dn_types="1", method="TrpA1", control="empty_split",
        behaviour_text="activation of aDN2 alone sufficient to induce antennal grooming", **cl("front_legs"), role="main", where="Fig. 2B", notes=han)
rec(**HA, dn_name="aDN1", line="aDN1 spGAL4 (line not named for Fig. 7)", n_dn_types="1", method="CsChrimson", control="empty_split",
    behaviour_text="grooming that did not outlast the red light", **cl("front_legs"), role="secondary", where="Fig. 7", notes="")
rec(**HA, dn_name="aDN2", line="aDN2-spGAL4-2", n_dn_types="1", method="CsChrimson", control="empty_split",
    behaviour_text="antennal grooming that does not persist after the light", **cl("front_legs"), role="secondary", where="Fig. 7; Video 5", notes="")
rec(**HA, dn_name="aDN (aDN1-3)", line="aDN-LexA (R18C11-based)", n_dn_types=">1", method="TrpA1", control="empty_split",
    behaviour_text="antennal grooming with thermogenetic activation", **cl("front_legs"), role="main", where="Fig. 4-figure supplement 1A",
    notes="Labels three aDNs (source).")
rec(**HA, dn_name="aDN1", line="aBN1/aDN1-spGAL4", n_dn_types="1", method="TrpA1", control="empty_split",
    behaviour_text="antennal grooming", **cl("front_legs"), role="secondary", where="Fig. 2B",
    notes="Line also labels the brain interneuron aBN1, which itself drives grooming.")

# ---- Yang2024: Yang HH, Brezovec BE, ... Wilson RI. Cell 187:6290-6308.e27 (2024). PMC12778575 ----
YA = dict(source="Yang2024", prep="ball", access="full_text", headless="")
rec(**YA, dn_name="DNa02", line="R75C10-AD; R87D07-DBD + SPARC2-D-CsChrimson (unilateral)", n_dn_types="1", method="CsChrimson", control="unknown",
    behaviour_text="pulse triggered ipsilateral turn, no change in forward velocity; shorter ipsilateral strides", **cl("all_legs"), role="main",
    where="Fig. 4A-C; Fig. 3D", notes="Control: same-genotype flies without CsChrimson in DNa02, scored blind (not a listed control type).")
rec(**YA, dn_name="DNa02", line="R75C10-AD; R87D07-DBD + SPARC2-D-CsChrimson (bilateral)", n_dn_types="1", method="CsChrimson", control="unknown",
    behaviour_text="bilateral activation decreased forward velocity without change in heading", **cl("all_legs"), role="secondary",
    where="Fig. S6A-C", notes="")
rec(**YA, dn_name="DNg13", line="current injection (VT027166-AD; VT009857-DBD > GFP for targeting)", n_dn_types="1", method="current", control="none",
    behaviour_text="depolarisation triggered ipsilateral turning; contralateral strides lengthened", **cl("all_legs"), role="main",
    where="Fig. 4G-I", notes="Unilateral whole-cell current steps; n=6. The line also labels an ascending neuron, hence current injection.")

# ---- Rayshubskiy2025: Rayshubskiy A, Holtz SL, Bates AS, ... Wilson RI. eLife 13:RP102230 (2025). PMC12279373 ----
rec(source="Rayshubskiy2025", dn_name="DNa02", line="SS00730 + hsFLP ReaChR (stochastic)", n_dn_types="1", method="ReaChR", prep="ball", control="unknown",
    behaviour_text="light evoked a small average steering bias in the ipsilateral direction", **cl("all_legs"), role="weak",
    where="Fig. 8A-C", access="full_text", headless="", notes="Control: bilateral-expression siblings. No DNa01 activation in this paper (silencing only).")

# ---- Guo2022: Guo L, Zhang N, Simpson JH. Curr Biol 32:823-833.e4 (2022). Full text read in browser (cell.com, open access) ----
G = dict(source="Guo2022", access="full_text", headless="")
rec(**G, dn_name="DNg12", line="VT025739-p65ADZ; VT025999-ZpGDBD + Otd-FLP (brain-restricted CsChrimson)", n_dn_types="1", method="CsChrimson",
    prep="free", control="unknown", behaviour_text="front leg rubbing alternating with head sweeps toward the ventral head", **cl("front_legs"),
    role="main", where="Fig. 1F", notes="Undusted males in a recording chamber. Control 'Control_DNg12' has the same genotype (difference not stated in text read). Screen line ss02608 also labels non-DN classes.")
rec(**G, dn_name="DNg12", line="VT025739-p65ADZ; VT025999-ZpGDBD + Otd-FLP", n_dn_types="1", method="CsChrimson", prep="ball", control="unknown",
    behaviour_text="ventral head sweeps with front leg rubbing", **cl("front_legs"), role="main", where="Fig. 1K; Video S1-S2", notes="Fly on a ball.")
rec(**G, dn_name="DNg12", line="ss02608 stochastic subsets (unilateral DNg12)", n_dn_types="1", method="CsChrimson", prep="free", control="unknown",
    behaviour_text="unilateral activation induced single-legged head sweeps", **cl("front_legs"), role="secondary", where="Fig. 4A-B", notes="")
rec(**G, dn_name="DNg11", line="ss01550 (VT037583-p65ADZ; VT025598-ZpGDBD)", n_dn_types="1", method="Chrimson", prep="free", control="empty_split",
    behaviour_text="front leg rubbing in undusted flies", **cl("front_legs"), role="main", where="Fig. 1G,I; Fig. S1P",
    notes="ChrimsonR; control BPp65ADZp; BPZpGDBD (empty split).")
for ln in ["ss02391", "ss01579", "ss02617"]:
    rec(**G, dn_name="DNg11", line=ln, n_dn_types="1", method="Chrimson", prep="free", control="unknown",
        behaviour_text="isolated front leg rubbing upon optogenetic activation", **cl("front_legs"), role="main", where="Fig. S1C-I", notes="")
rec(**G, dn_name="DNg11", line="ss01550 unilateral", n_dn_types="1", method="Chrimson", prep="free", control="unknown",
    behaviour_text="unilateral activation drove front leg rubbing with both legs", **cl("front_legs"), role="secondary", where="Fig. 5B", notes="")
rec(**G, dn_name="aDN", line="R18C11-GAL4", n_dn_types=">1", method="Chrimson", prep="free", control="empty_split",
    behaviour_text="head sweeps only, targeting the antenna", **cl("front_legs"), role="main", where="Fig. 1H-J; Video S3",
    notes="R18C11 labels several aDNs (Hampel2015).")
rec(**G, dn_name="aDN1", line="aDN stochastic unilateral (aDN1-L or aDN1-R)", n_dn_types="1", method="Chrimson", prep="free", control="unknown",
    behaviour_text="unilateral aDN1 activation initiated single-legged head sweeps", **cl("front_legs"), role="secondary", where="Fig. 4C-D", notes="")

# ---- Wang2020: Wang F, Wang K, Forknall N, Patrick C, Yang T, Parekh R, Bock D, Dickson BJ. Nature 579:101-105 (2020). PMC7687045 ----
WG = dict(source="Wang2020", dn_name="oviDN", n_dn_types="1", method="CsChrimson", prep="free", control="none", access="full_text", headless="")
rec(**WG, line="oviDN-SS1", behaviour_text="abdomen bending, ovipositor extrusion and egg deposition in mated females", **cl("abdomen"), role="main",
    where="Fig. 1c-d", notes="Line labels one oviDNa and one oviDNb per hemisphere (one literature type, two sub-types). No activation control described.")
rec(**WG, line="oviDN-SS2", behaviour_text="reliably induced oviposition behaviour in mated females", **cl("abdomen"), role="main",
    where="Fig. 1c-d", notes="oviDNa and oviDNb; also weakly labels pMP1.")
rec(**WG, line="oviDN-SS1 and oviDN-SS2", behaviour_text="bending and extrusion in virgins and mated; egg deposition only in mated", **cl("abdomen"),
    role="secondary", where="Fig. 2c-e; Extended Data Fig. 6", notes="")

# ---- Lima2005: Lima SQ, Miesenbock G. Cell 121:141-152 (2005). Full text read in browser (cell.com open archive) ----
LM = dict(source="Lima2005", dn_name="giant fibre (GF)", line="GAL4-c17", n_dn_types="1", method="P2X2", prep="free", control="unknown",
          access="full_text", headless="")
rec(**LM, behaviour_text="jumping, then wing opening, wing beating and flight", **cl("takeoff"), role="main", where="Fig. 3B; Fig. 4D; Movie S2",
    notes="c17 expresses P2X2 in only the two GF neurons. Escape in 63% of trials. Controls: P2X2 or caged ATP omitted; P2X2 in non-GF lines c217, c370.")
rec(**LM, behaviour_text="flight initiated by photostimulation in blind norpA flies", **cl("wings"), role="secondary", where="Fig. 3B; Movie S2", notes="")

# ---- vonReyn2014: von Reyn CR, Breads P, Peek MY, ... Card GM. Nat Neurosci 17:962-970 (2014). Full text: Janelia PDF saved by a web fetch, read locally ----
VR = dict(source="vonReyn2014", dn_name="giant fibre (GF)", n_dn_types="1", access="full_text", headless="")
rec(**VR, line="GF split-GAL4 (R17A04-p65ADZp; R68A06-ZpGdbd)", method="CsChrimson", prep="free", control="no_retinal",
    behaviour_text="CsChrimson activation of the GFs produced only short-mode escapes", **cl("takeoff"), role="main", where="Fig. 2e,f",
    notes="Unrestrained flies, n=11; controls same genotype without retinal. GFs drive no active wing elevation.")
rec(**VR, line="GF split-GAL4 > P2X2, ATP micro-injection", method="P2X2", prep="ball", control="none",
    behaviour_text="each GF spike followed by middle-leg extension and flight initiation", **cl("takeoff"), role="main", where="Fig. 3c",
    notes="Head-fixed electrophysiology preparation (restrained, coded 'ball'); 27/27 trials in 5 flies.")
rec(**VR, line="GF split-GAL4 > GFP, somatic current injection", method="current", prep="ball", control="none",
    behaviour_text="Ca2+-mediated potentials only; no escape behaviour (0 of 3 flies)", **cl("none"), role="main", where="Fig. 3b",
    notes="Head-fixed preparation. Somatic current did not evoke GF Na+ spikes.")

# ---- Dombrovski2023: Dombrovski M, Peek MY, Park J-Y, ... Card GM. Nature 613:534-542 (2023). PMC9849133 ----
DO = dict(source="Dombrovski2023", method="CsChrimson", prep="free", control="empty_split", access="full_text", headless="")
don = "FlyPEZ; DN-specific split lines listed in Supp. Table 2 (not read); controls empty split and DL wild type."
rec(**DO, dn_name="DNp11", line="DNp11 split-GAL4 (Supp. Table 2)", n_dn_types="1", behaviour_text="activation drove flies to lean forwards",
    **cl("all_legs"), role="main", where="Fig. 1e-g", notes=don+" Source names no main effect; the postural shift precedes takeoff and occurs in most trials.")
rec(**DO, dn_name="DNp11", line="DNp11 split-GAL4 (Supp. Table 2)", n_dn_types="1", behaviour_text="forward takeoffs; takeoff rate significantly increased (15-40%)",
    **cl("takeoff"), role="secondary", where="Fig. 1h-i; Extended Data Fig. 1e-f", notes=don)
rec(**DO, dn_name="DNp02", line="DNp02 split-GAL4 (Supp. Table 2)", n_dn_types="1", behaviour_text="activation promoted backward leaning; takeoff rate not increased",
    **cl("all_legs"), role="main", where="Fig. 1e-g; Extended Data Fig. 1e", notes=don)
rec(**DO, dn_name="DNp04", line="DNp04 split-GAL4 (Supp. Table 2)", n_dn_types="1", behaviour_text="takeoff rate increased; omnidirectional, almost exclusively long-mode takeoffs",
    **cl("takeoff"), role="main", where="Fig. 1i; Extended Data Fig. 1e-h", notes=don+" Only behaviour reported for this line.")
rec(**DO, dn_name="DNp02,DNp04", line="combination line (Supp. Table 2)", n_dn_types=">1", behaviour_text="strong bias towards backward takeoffs; takeoff rate increased",
    **cl("takeoff"), role="main", where="Fig. 1h-i; Extended Data Fig. 1e", notes=don)
rec(**DO, dn_name="DNp02,DNp04,DNp06", line="combination line (Supp. Table 2)", n_dn_types=">1", behaviour_text="takeoff rate increased; less backward postural shift",
    **cl("takeoff"), role="main", where="Extended Data Fig. 1e-h", notes=don)
rec(**DO, dn_name="giant fibre (GF)", line="not stated in text read", n_dn_types="1", behaviour_text="takeoff >90%, short-mode, no postural adjustment",
    **cl("takeoff"), role="weak", where="Extended Data Fig. 1h", notes=don+" Unclear whether GF was retested or cited as a comparator.")
